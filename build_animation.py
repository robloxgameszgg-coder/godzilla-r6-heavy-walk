#!/usr/bin/env python3
"""Build a native Roblox KeyframeSequence for a default R6 rig, then serialize to RBXM."""
import math, xml.etree.ElementTree as ET
from pathlib import Path
OUT = Path(__file__).resolve().parent

def cframe_node(parent, name, xyz, rxyz):
    el = ET.SubElement(parent, 'CoordinateFrame', {'name': name})
    x, y, z = xyz
    for k,v in [('X',x),('Y',y),('Z',z)]: ET.SubElement(el,k).text = f'{v:.9g}'
    rx, ry, rz = rxyz
    # Roblox CFrame.Angles uses Rz * Ry * Rx matrix composition.
    cx,sx=math.cos(rx),math.sin(rx); cy,sy=math.cos(ry),math.sin(ry); cz,sz=math.cos(rz),math.sin(rz)
    m=((cz*cy, cz*sy*sx-sz*cx, cz*sy*cx+sz*sx),
       (sz*cy, sz*sy*sx+cz*cx, sz*sy*cx-cz*sx),
       (-sy, cy*sx, cy*cx))
    for row in range(3):
        for col in range(3): ET.SubElement(el, f'R{row}{col}').text = f'{m[row][col]:.9g}'

def prop(parent, tag, name, value):
    e=ET.SubElement(parent,tag,{'name':name}); e.text=str(value)

def pose(parent, name, xyz=(0,0,0), rxyz=(0,0,0), children=()):
    item=ET.SubElement(parent,'Item',{'class':'Pose','referent':f'RBX{pose.counter}'})
    pose.counter += 1
    p=ET.SubElement(item,'Properties')
    prop(p,'string','Name',name)
    cframe_node(p,'CFrame',xyz,rxyz)
    prop(p,'token','EasingStyle',0) # Linear between authored samples
    prop(p,'token','EasingDirection',0) # In
    prop(p,'float','Weight',1)
    for child in children: child(item)
    return item
pose.counter=1

root=ET.Element('roblox',{'version':'4'})
seq=ET.SubElement(root,'Item',{'class':'KeyframeSequence','referent':'RBX0'})
p=ET.SubElement(seq,'Properties')
prop(p,'string','Name','Godzilla_R6_Heavy_Walk')
prop(p,'bool','Loop','true')
prop(p,'token','Priority',2) # AnimationPriority.Movement
# walking cycle, with a small dinosaur-like forward pitch and heavy alternating stride
for frame in range(9):
    t=frame*0.25
    ph=2*math.pi*frame/8
    # All channels wrap exactly at t=2.0 for a seamless loop.
    stride=math.sin(ph); lift=max(0.0, math.cos(ph*2))
    kf=ET.SubElement(seq,'Item',{'class':'Keyframe','referent':f'RBXK{frame}'})
    kp=ET.SubElement(kf,'Properties')
    prop(kp,'string','Name','End' if frame==8 else f'Walk_{frame:02d}')
    prop(kp,'float','Time',f'{t:.3f}')
    torso_xyz=(0, 0.04+0.045*math.cos(ph*2), 0)
    torso_rot=(-0.10 + 0.035*math.cos(ph*2), 0.025*stride, 0.035*stride)
    # RootJoint pose: HRP -> Torso; nested poses correspond to R6 Motor6D Part1 names.
    def head(k): pose(k,'Head',(0,0,0), (0.035*stride, -0.018*stride, -0.025*stride))
    def larm(k): pose(k,'Left Arm',(0,0,0), (0.22*stride,0,-0.04))
    def rarm(k): pose(k,'Right Arm',(0,0,0), (-0.22*stride,0,0.04))
    def lleg(k): pose(k,'Left Leg',(0,0,0), (0.47*stride,0,0))
    def rleg(k): pose(k,'Right Leg',(0,0,0), (-0.47*stride,0,0))
    pose(kf,'HumanoidRootPart', (0,0,0),(0,0,0), children=[
        lambda hrp: pose(hrp,'Torso',torso_xyz,torso_rot,children=[head,larm,rarm,lleg,rleg])
    ])
ET.indent(root, space='  ')
xml_path=OUT/'Godzilla_R6_Heavy_Walk.rbxmx'
ET.ElementTree(root).write(xml_path,encoding='utf-8',xml_declaration=True)
print(xml_path)
