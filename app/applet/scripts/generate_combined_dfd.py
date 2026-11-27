#!/usr/bin/env python3
"""
Scrubmark DFD Suite Generator - Master All-Levels DFD in Gane & Sarson Notation
Theme: Plain Dark Mode (#000000 background, #18181b fills, #27272a headers, #d4d4d8 borders)
All elements use absolute root parent="1" coordinates to ensure 100% arrow snapping and zero detached connectors.
"""

import html
import os

def escape_xml(s):
    return html.escape(s, quote=True)

class DiagramBuilder:
    def __init__(self, diag_id, name, width=1350, height=850):
        self.diag_id = diag_id
        self.name = name
        self.width = width
        self.height = height
        self.cells = []

    def add_title(self, title, subtitle):
        cid = f"{self.diag_id}_title"
        val = f"&lt;b style=&quot;font-size: 16px;&quot;&gt;{escape_xml(title)}&lt;/b&gt;&lt;br&gt;&lt;span style=&quot;font-size: 12px; color: #a1a1aa;&quot;&gt;{escape_xml(subtitle)}&lt;/span&gt;"
        style = "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontColor=#ffffff;"
        self.cells.append(f'<mxCell id="{cid}" value="{val}" style="{style}" vertex="1" parent="1"><mxGeometry x="250" y="20" width="850" height="45" as="geometry" /></mxCell>')

    def add_boundary(self, bid, label, x, y, w, h):
        style = "swimlane;startSize=26;rounded=1;strokeColor=#52525b;strokeWidth=1.5;dashed=1;dashPattern=5 5;fillColor=#09090b;fontColor=#f4f4f5;fontSize=11;fontStyle=1;collapsible=0;"
        self.cells.append(f'<mxCell id="{bid}" value="{escape_xml(label)}" style="{style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')

    def add_entity(self, eid, tag, name, subtitle, x, y, w=160, h=80):
        val = f"&lt;b style=&quot;font-size: 10px; color: #a1a1aa;&quot;&gt;{escape_xml(tag)}&lt;/b&gt;&lt;br&gt;&lt;b style=&quot;font-size: 12px;&quot;&gt;{escape_xml(name)}&lt;/b&gt;"
        if subtitle:
            val += f"&lt;br&gt;&lt;span style=&quot;font-size: 10px; color: #a1a1aa;&quot;&gt;{escape_xml(subtitle)}&lt;/span&gt;"
        style = "rounded=0;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#d4d4d8;strokeWidth=2;fontColor=#ffffff;fontSize=12;"
        self.cells.append(f'<mxCell id="{eid}" value="{val}" style="{style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')

    def add_gs_process(self, pid, pnum, pname, x, y, w=185, h_body=62, h_top=26):
        top_id = f"{pid}_top"
        body_id = f"{pid}_body"
        top_val = f"&lt;b&gt;{escape_xml(pnum)}&lt;/b&gt;"
        top_style = "rounded=1;arcSize=25;absoluteArcSize=1;whiteSpace=wrap;html=1;fillColor=#27272a;strokeColor=#e4e4e7;strokeWidth=2;fontColor=#ffffff;fontSize=11;align=center;"
        body_val = f"&lt;b&gt;{escape_xml(pname)}&lt;/b&gt;"
        body_style = "rounded=1;arcSize=14;absoluteArcSize=1;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#e4e4e7;strokeWidth=2;fontColor=#f4f4f5;fontSize=11;align=center;verticalAlign=middle;"
        
        self.cells.append(f'<mxCell id="{top_id}" value="{top_val}" style="{top_style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h_top}" as="geometry" /></mxCell>')
        self.cells.append(f'<mxCell id="{body_id}" value="{body_val}" style="{body_style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y + h_top}" width="{w}" height="{h_body}" as="geometry" /></mxCell>')
        return top_id, body_id

    def add_gs_datastore(self, did, dnum, dname, subtitle, x, y, w_id=45, w_body=165, h=48):
        id_cell = f"{did}_id"
        name_cell = f"{did}_name"
        id_val = f"&lt;b&gt;{escape_xml(dnum)}&lt;/b&gt;"
        id_style = "rounded=0;whiteSpace=wrap;html=1;fillColor=#27272a;strokeColor=#d4d4d8;strokeWidth=1.5;fontColor=#ffffff;fontSize=11;align=center;"
        
        name_val = f"&lt;b&gt;{escape_xml(dname)}&lt;/b&gt;"
        if subtitle:
            name_val += f"&lt;br&gt;&lt;span style=&quot;font-size: 10px; color: #a1a1aa;&quot;&gt;{escape_xml(subtitle)}&lt;/span&gt;"
        name_style = "shape=partialRectangle;right=0;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#d4d4d8;strokeWidth=1.5;fontColor=#f4f4f5;fontSize=11;align=left;spacingLeft=10;"
        
        self.cells.append(f'<mxCell id="{id_cell}" value="{id_val}" style="{id_style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w_id}" height="{h}" as="geometry" /></mxCell>')
        self.cells.append(f'<mxCell id="{name_cell}" value="{name_val}" style="{name_style}" vertex="1" parent="1"><mxGeometry x="{x + w_id}" y="{y}" width="{w_body}" height="{h}" as="geometry" /></mxCell>')
        return id_cell, name_cell

    def add_flow(self, fid, label, source_id, target_id, exit_p=None, entry_p=None, points=None):
        style = "edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#d4d4d8;strokeWidth=1.5;fontColor=#f4f4f5;fontSize=10;labelBackgroundColor=#18181b;"
        if exit_p:
            style += f"exitX={exit_p[0]};exitY={exit_p[1]};exitDx=0;exitDy=0;"
        if entry_p:
            style += f"entryX={entry_p[0]};entryY={entry_p[1]};entryDx=0;entryDy=0;"
        
        pts_xml = ""
        if points and len(points) > 0:
            pts_xml = "<Array as=\"points\">" + "".join([f'<mxPoint x="{px}" y="{py}" />' for px, py in points]) + "</Array>"
            
        xml = f'<mxCell id="{fid}" value="{escape_xml(label)}" style="{style}" edge="1" parent="1" source="{source_id}" target="{target_id}"><mxGeometry relative="1" as="geometry">{pts_xml}</mxGeometry></mxCell>'
        self.cells.append(xml)

    def to_xml(self):
        cells_xml = "\n        ".join(self.cells)
        return f"""  <diagram id="{self.diag_id}" name="{escape_xml(self.name)}">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.width}" pageHeight="{self.height}" background="#000000" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        {cells_xml}
      </root>
    </mxGraphModel>
  </diagram>"""

def build_all_diagrams():
    diagrams = []

    # =========================================================================
    # PAGE 1: CONTEXT DIAGRAM (LEVEL 0 / SYSTEM LEVEL)
    # =========================================================================
    p1 = DiagramBuilder("p1_context", "Context Diagram (System Level 0)")
    p1.add_title("CONTEXT DIAGRAM (SYSTEM LEVEL 0)", "Scrubmark: A Centralized Cross-Platform Video Review and Annotation System for Timeless Creations")
    
    p0_top, p0_body = p1.add_gs_process("cd_p0", "0", "Scrubmark Video Review & Annotation System", 520, 310, w=280, h_body=90, h_top=32)
    p1.add_entity("cd_e1", "EXTERNAL ENTITY", "Video Creator / Owner", "(Timeless Creations)", 50, 320, 180, 85)
    p1.add_entity("cd_e2", "EXTERNAL ENTITY", "Client / Reviewer", "(Guest Reviewer)", 1070, 320, 180, 85)
    p1.add_entity("cd_e3", "EXTERNAL ENTITY", "Streaming Platform", "(YouTube / Google Drive)", 570, 110, 180, 75)
    
    # Flows E1 <-> P0
    p1.add_flow("cd_f1", "Registration & Login Credentials", "cd_e1", p0_body, (1, 0.25), (0, 0.35))
    p1.add_flow("cd_f2", "Project Name & Video Source URL", "cd_e1", p0_body, (1, 0.5), (0, 0.55))
    p1.add_flow("cd_f3", "Annotation Resolution Command", "cd_e1", p0_body, (1, 0.75), (0, 0.75))
    p1.add_flow("cd_f4", "Dashboard Metrics & Review Notes Stream", p0_body, "cd_e1", (0, 0.9), (0.5, 1), [(350, 423), (350, 450), (140, 450)])
    
    # Flows E3 <-> P0
    p1.add_flow("cd_f5", "Video URL Query & Stream Request", p0_top, "cd_e3", (0.35, 0), (0.35, 1))
    p1.add_flow("cd_f6", "Embedded Video Stream & Timecode Feed", "cd_e3", p0_top, (0.65, 1), (0.65, 0))
    
    # Flows E2 <-> P0
    p1.add_flow("cd_f7", "Video Playback & Time Scrub Controls", "cd_e2", p0_body, (0, 0.3), (1, 0.35))
    p1.add_flow("cd_f8", "Comment Text & Author Handle", "cd_e2", p0_body, (0, 0.7), (1, 0.65))
    p1.add_flow("cd_f9", "Synchronized Playhead & Live Markers", p0_body, "cd_e2", (1, 0.85), (0.5, 1), [(940, 418), (940, 450), (1160, 450)])
    diagrams.append(p1)

    # =========================================================================
    # PAGE 2: LEVEL 0 DFD (SUBSYSTEM LEVEL)
    # =========================================================================
    p2 = DiagramBuilder("p2_level0", "Level 0 DFD (Subsystems 1.0 - 4.0)", width=1400, height=900)
    p2.add_title("LEVEL 0 DATA FLOW DIAGRAM — GANE & SARSON NOTATION", "Decomposition of Process 0 into Subsystems 1.0, 2.0, 3.0, and 4.0")
    
    p2.add_entity("l0_e1", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 210, 160, 80)
    p2.add_entity("l0_e2", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 1190, 420, 160, 80)
    p2.add_entity("l0_e3", "EXTERNAL ENTITY E3", "Streaming Platform", "(YouTube / Drive)", 840, 90, 180, 70)
    
    p10_t, p10_b = p2.add_gs_process("p10", "1.0", "Authenticate User &\nManage Accounts", 300, 150)
    p20_t, p20_b = p2.add_gs_process("p20", "2.0", "Ingest Video &\nManage Review Projects", 580, 250, w=190)
    p30_t, p30_b = p2.add_gs_process("p30", "3.0", "Synchronize Playback &\nFrame Timecodes", 840, 270, w=190)
    p40_t, p40_b = p2.add_gs_process("p40", "4.0", "Capture & Resolve\nTimecoded Comments", 840, 530, w=190)
    
    d1_id, d1_nm = p2.add_gs_datastore("d1", "D1", "users", "(User Credentials & Salts)", 300, 380)
    d2_id, d2_nm = p2.add_gs_datastore("d2", "D2", "videos", "(Review Projects & Sources)", 580, 470)
    d3_id, d3_nm = p2.add_gs_datastore("d3", "D3", "comments", "(Timestamped Annotations)", 580, 650)
    
    p2.add_flow("fl0_1", "Login / Signup Credentials", "l0_e1", p10_b, (1, 0.25), (0, 0.35))
    p2.add_flow("fl0_2", "Auth Token & Profile Payload", p10_b, "l0_e1", (0, 0.8), (1, 0.7))
    p2.add_flow("fl0_3", "New Salt & Hash Record", p10_b, d1_nm, (0.4, 1), (0.4, 0))
    p2.add_flow("fl0_4", "Stored User Credentials", d1_nm, p10_b, (0.7, 0), (0.7, 1))
    p2.add_flow("fl0_5", "Validated Creator Session", p10_b, p20_b, (1, 0.5), (0, 0.2))
    p2.add_flow("fl0_6", "Project Name & Video URL", "l0_e1", p20_b, (1, 0.9), (0, 0.6), [(230, 282), (230, 314)])
    p2.add_flow("fl0_7", "New Video Project Record", p20_b, d2_nm, (0.5, 1), (0.5, 0))
    p2.add_flow("fl0_8", "Project List & Review Link", p20_b, "l0_e1", (0, 0.8), (0.5, 1), [(550, 327), (550, 350), (120, 350)])
    p2.add_flow("fl0_9", "Streaming Media Query", p30_t, "l0_e3", (0.35, 0), (0.35, 1))
    p2.add_flow("fl0_10", "Embedded Stream Buffer", "l0_e3", p30_t, (0.65, 1), (0.65, 0))
    p2.add_flow("fl0_11", "Video Project Metadata", d2_nm, p30_b, (1, 0.5), (0, 0.6), [(810, 494), (810, 334)])
    p2.add_flow("fl0_12", "Real-Time Scrub Controls", "l0_e2", p30_b, (0, 0.25), (1, 0.35), [(1100, 440), (1100, 317)])
    p2.add_flow("fl0_13", "Synchronized Playhead Timecode", p30_b, "l0_e2", (1, 0.7), (0, 0.5), [(1070, 340), (1070, 460)])
    p2.add_flow("fl0_14", "Playhead Second At Pause", p30_b, p40_t, (0.5, 1), (0.5, 0))
    p2.add_flow("fl0_15", "Review Note & Author Handle", "l0_e2", p40_b, (0, 0.85), (1, 0.4), [(1120, 488), (1120, 580)])
    p2.add_flow("fl0_16", "Resolve Comment Command", "l0_e1", p40_b, (0.5, 1), (0, 0.8), [(120, 607)])
    p2.add_flow("fl0_17", "New Comment Record", p40_b, d3_nm, (0, 0.4), (1, 0.3), [(820, 580), (820, 664)])
    p2.add_flow("fl0_18", "Comment List & Status", d3_nm, p40_b, (1, 0.8), (0, 0.8), [(810, 686), (810, 607)])
    p2.add_flow("fl0_19", "Updated Comment Feed", p40_b, "l0_e2", (1, 0.8), (0.5, 1), [(1070, 607), (1070, 530), (1270, 530)])
    p2.add_flow("fl0_20", "Aggregated Notes Stream", p40_b, "l0_e1", (0.2, 1), (0.8, 1), [(878, 730), (168, 730)])
    diagrams.append(p2)

    # =========================================================================
    # PAGE 3: LEVEL 2 DFD - SUBSYSTEM 1.0 (AUTHENTICATION)
    # =========================================================================
    p3 = DiagramBuilder("p3_l2_sub1", "Level 2 DFD - Subsystem 1.0 (Auth)")
    p3.add_title("LEVEL 2 DFD: SUBSYSTEM 1.0 (AUTHENTICATION)", "Decomposition of Process 1.0 into Subprocesses 1.1, 1.2, and 1.3")
    p3.add_boundary("b_sub1", "Subsystem 1.0 Boundary: Authenticate User & Creator Accounts", 240, 90, 780, 560)
    p3.add_entity("e1_sub1", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 200, 160, 80)
    d1_sub1_id, d1_sub1_nm = p3.add_gs_datastore("d1_s1", "D1", "users", "(Stored Salt & Hash)", 1060, 200)
    
    # Subprocesses at absolute coordinates (x >= 280)
    p11_t, p11_b = p3.add_gs_process("p11", "1.1", "Register Creator Account &\nGenerate Salt", 280, 150, w=210)
    p12_t, p12_b = p3.add_gs_process("p12", "1.2", "Verify Login Password &\nIssue Session Token", 525, 310, w=210)
    p13_t, p13_b = p3.add_gs_process("p13", "1.3", "Manage Session State &\nHandle Logout", 770, 470, w=210)
    
    p3.add_flow("fl_s1_1", "New Creator Registration Details", "e1_sub1", p11_b, (1, 0.3), (0, 0.5))
    p3.add_flow("fl_s1_2", "Write New User (email, salt, hash)", p11_b, d1_sub1_id, (1, 0.5), (0, 0.3), [(520, 207), (1030, 207), (1030, 214)])
    p3.add_flow("fl_s1_3", "Login Credentials (email, password)", "e1_sub1", p12_b, (1, 0.7), (0, 0.4), [(210, 256), (210, 360)])
    p3.add_flow("fl_s1_4", "User Salt & Hash Query", p12_b, d1_sub1_id, (1, 0.3), (0, 0.6))
    p3.add_flow("fl_s1_5", "Stored Hash Record", d1_sub1_id, p12_b, (0, 0.85), (1, 0.7))
    p3.add_flow("fl_s1_6", "Verified Session Payload", p12_b, p13_t, (0.5, 1), (0.2, 0))
    p3.add_flow("fl_s1_7", "Session Token & Active Profile", p12_b, "e1_sub1", (0, 0.8), (0.5, 1), [(480, 385), (480, 420), (120, 420)])
    p3.add_flow("fl_s1_8", "Clear Session & Logout Confirmation", p13_b, "e1_sub1", (0.5, 1), (0.8, 1), [(875, 600), (168, 600)])
    diagrams.append(p3)

    # =========================================================================
    # PAGE 4: LEVEL 2 DFD - SUBSYSTEM 2.0 (VIDEO INGESTION)
    # =========================================================================
    p4 = DiagramBuilder("p4_l2_sub2", "Level 2 DFD - Subsystem 2.0 (Video Ingestion)")
    p4.add_title("LEVEL 2 DFD: SUBSYSTEM 2.0 (VIDEO INGESTION & MANAGEMENT)", "Decomposition of Process 2.0 into Subprocesses 2.1, 2.2, and 2.3")
    p4.add_boundary("b_sub2", "Subsystem 2.0 Boundary: Ingest Video & Manage Review Projects", 240, 90, 780, 560)
    p4.add_entity("e1_sub2", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 180, 160, 80)
    p4.add_entity("e2_sub2", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 1060, 480, 160, 80)
    d2_sub2_id, d2_sub2_nm = p4.add_gs_datastore("d2_s2", "D2", "videos", "(Projects & Sources)", 1060, 180)
    
    p21_t, p21_b = p4.add_gs_process("p21", "2.1", "Ingest & Validate Video URL\n(YouTube / Google Drive)", 280, 150, w=220)
    p22_t, p22_b = p4.add_gs_process("p22", "2.2", "Create Project Record &\nGenerate Shareable Link", 525, 310, w=220)
    p23_t, p23_b = p4.add_gs_process("p23", "2.3", "Query Video Projects &\nRetrieve Metadata", 760, 470, w=220)
    
    p4.add_flow("fl_s2_1", "Project Title & Raw Video URL", "e1_sub2", p21_b, (1, 0.3), (0, 0.5))
    p4.add_flow("fl_s2_2", "Parsed Source (type, id, embedUrl)", p21_b, p22_t, (0.5, 1), (0.2, 0))
    p4.add_flow("fl_s2_3", "Commit New Video Project", p22_b, d2_sub2_id, (1, 0.3), (0, 0.5))
    p4.add_flow("fl_s2_4", "Created Project Summary & Link", p22_b, "e1_sub2", (0, 0.6), (0.5, 1), [(500, 373), (500, 390), (120, 390)])
    p4.add_flow("fl_s2_5", "Dashboard Video List Request", "e1_sub2", p23_b, (0.7, 1), (0, 0.5), [(152, 490), (730, 490)])
    p4.add_flow("fl_s2_6", "Fetch Active Projects Query", p23_b, d2_sub2_id, (0.7, 0), (0.3, 1), [(914, 300), (1080, 300), (1080, 228)])
    p4.add_flow("fl_s2_7", "Stored Projects Record Set", d2_sub2_id, p23_b, (0.7, 1), (0.9, 0), [(1100, 228), (1100, 330), (958, 330)])
    p4.add_flow("fl_s2_8", "Render Project Cards & Metrics", p23_b, "e1_sub2", (0.3, 1), (0.3, 1), [(826, 580), (88, 580)])
    p4.add_flow("fl_s2_9", "Load Video Project Context", p23_b, "e2_sub2", (1, 0.5), (0, 0.5))
    diagrams.append(p4)

    # =========================================================================
    # PAGE 5: LEVEL 2 DFD - SUBSYSTEM 3.0 (PLAYBACK & SYNC)
    # =========================================================================
    p5 = DiagramBuilder("p5_l2_sub3", "Level 2 DFD - Subsystem 3.0 (Playback & Sync)")
    p5.add_title("LEVEL 2 DFD: SUBSYSTEM 3.0 (PLAYBACK & TIMECODE SYNC)", "Decomposition of Process 3.0 into Subprocesses 3.1, 3.2, and 3.3")
    p5.add_boundary("b_sub3", "Subsystem 3.0 Boundary: Synchronize Playback & Frame Timecodes", 240, 90, 780, 560)
    p5.add_entity("e3_sub3", "EXTERNAL ENTITY E3", "Streaming Platform", "(YouTube / Drive)", 40, 160, 160, 80)
    p5.add_entity("e2_sub3", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 1060, 320, 160, 80)
    
    p31_t, p31_b = p5.add_gs_process("p31", "3.1", "Mount Embedded Player &\nBind Event Listeners", 280, 150, w=220)
    p32_t, p32_b = p5.add_gs_process("p32", "3.2", "Poll Playhead Seconds &\nFormat Timecode Display", 525, 310, w=220)
    p33_t, p33_b = p5.add_gs_process("p33", "3.3", "Handle Seek Command &\nAlign Frame Playhead", 760, 470, w=220)
    
    p5.add_flow("fl_s3_1", "IFrame API Handshake & Ready Event", "e3_sub3", p31_b, (1, 0.3), (0, 0.5))
    p5.add_flow("fl_s3_2", "Player Instance Ready Signal", p31_b, p32_t, (0.5, 1), (0.2, 0))
    p5.add_flow("fl_s3_3", "Continuous Playhead Stream (250ms)", "e3_sub3", p32_b, (1, 0.7), (0, 0.4), [(210, 216), (210, 360)])
    p5.add_flow("fl_s3_4", "Synchronized MM:SS Timecode & Needle", p32_b, "e2_sub3", (1, 0.5), (0, 0.5))
    p5.add_flow("fl_s3_5", "Seek / Scrub Request (timestamp click)", "e2_sub3", p33_b, (0, 0.8), (1, 0.5))
    p5.add_flow("fl_s3_6", "Execute player.seekTo(targetSec)", p33_b, "e3_sub3", (0, 0.6), (0.5, 1), [(730, 537), (120, 537)])
    p5.add_flow("fl_s3_7", "Playhead Jump Confirmation", p33_t, p32_b, (0.2, 0), (0.8, 1))
    diagrams.append(p5)

    # =========================================================================
    # PAGE 6: LEVEL 2 DFD - SUBSYSTEM 4.0 (COMMENTS & ANNOTATIONS)
    # =========================================================================
    p6 = DiagramBuilder("p6_l2_sub4", "Level 2 DFD - Subsystem 4.0 (Comments)")
    p6.add_title("LEVEL 2 DFD: SUBSYSTEM 4.0 (COMMENTS & ANNOTATIONS)", "Decomposition of Process 4.0 into Subprocesses 4.1, 4.2, 4.3, and 4.4")
    p6.add_boundary("b_sub4", "Subsystem 4.0 Boundary: Capture & Resolve Timecoded Comments", 240, 90, 780, 580)
    p6.add_entity("e2_sub4", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 40, 140, 160, 80)
    p6.add_entity("e1_sub4", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 480, 160, 80)
    d2_sub4_id, d2_sub4_nm = p6.add_gs_datastore("d2_s4", "D2", "videos", "(Project Records)", 1060, 140)
    d3_sub4_id, d3_sub4_nm = p6.add_gs_datastore("d3_s4", "D3", "comments", "(Timestamped Notes)", 1060, 480)
    
    p41_t, p41_b = p6.add_gs_process("p41", "4.1", "Latch Playhead Timecode &\nDraft Review Note", 275, 145, w=200)
    p42_t, p42_b = p6.add_gs_process("p42", "4.2", "Verify Project Context &\nSanitize Annotation", 515, 280, w=200)
    p43_t, p43_b = p6.add_gs_process("p43", "4.3", "Commit Comment to Store &\nBroadcast Live Marker", 755, 410, w=200)
    p44_t, p44_b = p6.add_gs_process("p44", "4.4", "Resolve Comment Status &\nUpdate Review Trail", 515, 530, w=200)
    
    p6.add_flow("fl_s4_1", "Draft Note & Author Handle", "e2_sub4", p41_b, (1, 0.4), (0, 0.5))
    p6.add_flow("fl_s4_2", "Latched Timestamp & Note Payload", p41_b, p42_t, (0.5, 1), (0.2, 0))
    p6.add_flow("fl_s4_3", "Validate Project UUID Query", p42_b, d2_sub4_id, (1, 0.3), (0, 0.5))
    p6.add_flow("fl_s4_4", "Sanitized Comment Object", p42_b, p43_t, (0.8, 1), (0.2, 0))
    p6.add_flow("fl_s4_5", "Write Comment Record (id, text, time)", p43_b, d3_sub4_id, (1, 0.5), (0, 0.3))
    p6.add_flow("fl_s4_6", "Live Timeline Marker & Stream Update", p43_b, "e2_sub4", (0, 0.3), (0.7, 1), [(480, 447), (480, 270), (152, 270), (152, 220)])
    p6.add_flow("fl_s4_7", "New Note Alert for Creator", p43_b, "e1_sub4", (0.2, 1), (1, 0.3), [(795, 520), (200, 520)])
    p6.add_flow("fl_s4_8", "Resolve Comment Command (ID)", "e1_sub4", p44_b, (1, 0.7), (0, 0.5))
    p6.add_flow("fl_s4_9", "Update Resolution Status (resolved: true)", p44_b, d3_sub4_id, (1, 0.5), (0, 0.7))
    diagrams.append(p6)

    # =========================================================================
    # PAGE 7: LEVEL 3 DFD - PROCESS 1.2 (PBKDF2 PASSWORD VERIFICATION)
    # 3-digit numbering: 1.2.1, 1.2.2, 1.2.3, 1.2.4
    # =========================================================================
    p7 = DiagramBuilder("p7_l3_p12", "Level 3 DFD - 1.2 (PBKDF2 Verification)")
    p7.add_title("LEVEL 3 DFD: PROCESS 1.2 (VERIFY LOGIN PASSWORD & ISSUE SESSION)", "Gane & Sarson Notation | 3-Digit Decomposition: 1.2.1 to 1.2.4")
    p7.add_boundary("b_l3_1", "Level 3 Boundary: Process 1.2 (Verify Password & Session)", 260, 90, 730, 560)
    p7.add_entity("e1_l3_1", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 150, 160, 80)
    d1_l3_1_id, d1_l3_1_nm = p7.add_gs_datastore("d1_l3_1", "D1", "users", "(Stored Salt & Hash)", 1050, 150)
    
    p121_t, p121_b = p7.add_gs_process("p121", "1.2.1", "Ingest Login Email &\nPassword Input", 300, 145, w=180)
    p122_t, p122_b = p7.add_gs_process("p122", "1.2.2", "Retrieve User Salt &\nReference Hash", 750, 145, w=180)
    p123_t, p123_b = p7.add_gs_process("p123", "1.2.3", "Compute PBKDF2\nSHA-512 Hash", 530, 310, w=190)
    p124_t, p124_b = p7.add_gs_process("p124", "1.2.4", "Compare Hashes &\nIssue Auth Session", 530, 480, w=190)
    
    # Perfectly aligned flows
    p7.add_flow("fl_l3_1_1", "Raw Login Credentials", "e1_l3_1", p121_b, (1, 0.5), (0, 0.5))
    p7.add_flow("fl_l3_1_2", "Sanitized Email Key", p121_b, p122_b, (1, 0.5), (0, 0.5))
    p7.add_flow("fl_l3_1_3", "User Lookup Query", p122_b, d1_l3_1_id, (1, 0.35), (0, 0.35))
    p7.add_flow("fl_l3_1_4", "Stored Salt & Target Hash", d1_l3_1_id, p122_b, (0, 0.75), (1, 0.75))
    p7.add_flow("fl_l3_1_5", "Stored Hex Salt", p122_b, p123_t, (0.3, 1), (0.7, 0), [(804, 270), (663, 270)])
    p7.add_flow("fl_l3_1_6", "Cleartext Password String", p121_b, p123_t, (0.5, 1), (0.3, 0), [(390, 270), (587, 270)])
    p7.add_flow("fl_l3_1_7", "Calculated 64-Byte Hash", p123_b, p124_t, (0.5, 1), (0.5, 0))
    p7.add_flow("fl_l3_1_8", "Stored Reference Hash", p122_b, p124_b, (0.7, 1), (1, 0.5), [(876, 400), (760, 400), (760, 511)])
    p7.add_flow("fl_l3_1_9", "Session Payload (x-user-id, name)", p124_b, "e1_l3_1", (0, 0.5), (0.5, 1), [(400, 511), (400, 590), (120, 590)])
    diagrams.append(p7)

    # =========================================================================
    # PAGE 8: LEVEL 3 DFD - PROCESS 2.1 (PARSE VIDEO URL & DETECT SOURCE)
    # 3-digit numbering: 2.1.1, 2.1.2, 2.1.3, 2.1.4
    # =========================================================================
    p8 = DiagramBuilder("p8_l3_p21", "Level 3 DFD - 2.1 (Parse Video URL)")
    p8.add_title("LEVEL 3 DFD: PROCESS 2.1 (PARSE VIDEO URL & DETECT SOURCE TYPE)", "Gane & Sarson Notation | 3-Digit Decomposition: 2.1.1 to 2.1.4")
    p8.add_boundary("b_l3_2", "Level 3 Boundary: Process 2.1 (Parse & Validate Video Ingestion)", 260, 90, 730, 560)
    p8.add_entity("e1_l3_2", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 150, 160, 80)
    d2_l3_2_id, d2_l3_2_nm = p8.add_gs_datastore("d2_l3_2", "D2", "videos", "(Project Records)", 1050, 480)
    
    p211_t, p211_b = p8.add_gs_process("p211", "2.1.1", "Ingest URL String &\nSanitize Input", 300, 145, w=180)
    p212_t, p212_b = p8.add_gs_process("p212", "2.1.2", "Match Regex Patterns\n(YouTube vs Drive)", 750, 145, w=190)
    p213_t, p213_b = p8.add_gs_process("p213", "2.1.3", "Extract Media ID &\nBuild Embed URI", 530, 310, w=190)
    p214_t, p214_b = p8.add_gs_process("p214", "2.1.4", "Initialize Project Record\n& Metadata", 530, 480, w=190)
    
    p8.add_flow("fl_l3_2_1", "Video URL & Project Title", "e1_l3_2", p211_b, (1, 0.5), (0, 0.5))
    p8.add_flow("fl_l3_2_2", "Trimmed URL String", p211_b, p212_b, (1, 0.5), (0, 0.5))
    p8.add_flow("fl_l3_2_3", "Matched Source Type (youtube/drive)", p212_b, p213_t, (0.3, 1), (0.7, 0), [(807, 270), (663, 270)])
    p8.add_flow("fl_l3_2_4", "Sanitized Source Link", p211_b, p213_t, (0.5, 1), (0.3, 0), [(390, 270), (587, 270)])
    p8.add_flow("fl_l3_2_5", "Standardized Embed URL & Video ID", p213_b, p214_t, (0.5, 1), (0.5, 0))
    p8.add_flow("fl_l3_2_6", "New Video Record (UUID, title, source)", p214_b, d2_l3_2_id, (1, 0.5), (0, 0.5))
    p8.add_flow("fl_l3_2_7", "Project Summary & Shareable Review Link", p214_b, "e1_l3_2", (0, 0.5), (0.5, 1), [(400, 511), (400, 590), (120, 590)])
    diagrams.append(p8)

    # =========================================================================
    # PAGE 9: LEVEL 3 DFD - PROCESS 3.2 (POLL SECONDS & FORMAT TIMECODE)
    # 3-digit numbering: 3.2.1, 3.2.2, 3.2.3, 3.2.4
    # =========================================================================
    p9 = DiagramBuilder("p9_l3_p32", "Level 3 DFD - 3.2 (Poll & Format Timecode)")
    p9.add_title("LEVEL 3 DFD: PROCESS 3.2 (POLL SECONDS & FORMAT TIMECODE)", "Gane & Sarson Notation | 3-Digit Decomposition: 3.2.1 to 3.2.4")
    p9.add_boundary("b_l3_3", "Level 3 Boundary: Process 3.2 (Synchronize Playhead Timecode)", 260, 90, 730, 560)
    p9.add_entity("e3_l3_3", "EXTERNAL ENTITY E3", "Streaming Platform", "(YouTube / Drive)", 40, 150, 170, 80)
    p9.add_entity("e2_l3_3", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 1050, 320, 160, 80)
    
    p9.cells.append('<mxCell id="target_p41" value="&lt;b style=&quot;font-size: 10px; color: #a1a1aa;&quot;&gt;PROCESS 4.1&lt;/b&gt;&lt;br&gt;&lt;b style=&quot;font-size: 11px;&quot;&gt;Capture &amp;amp; Latch&lt;br&gt;Timecoded Annotation&lt;/b&gt;" style="rounded=1;arcSize=14;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#d4d4d8;strokeWidth=1.5;fontColor=#ffffff;fontSize=11;" vertex="1" parent="1"><mxGeometry x="40" y="480" width="170" height="60" as="geometry" /></mxCell>')
    
    p321_t, p321_b = p9.add_gs_process("p321", "3.2.1", "Poll Player API\nCurrent Time Offset", 300, 145, w=180)
    p322_t, p322_b = p9.add_gs_process("p322", "3.2.2", "Calculate Timecode\n(MM:SS & Frame Offset)", 740, 145, w=190)
    p323_t, p323_b = p9.add_gs_process("p323", "3.2.3", "Render Live Timecode HUD\n& Marker Sync", 740, 320, w=190)
    p324_t, p324_b = p9.add_gs_process("p324", "3.2.4", "Latch Exact Timestamp\non Comment Trigger", 520, 480, w=200)
    
    p9.add_flow("fl_l3_3_1", "Raw Player Seconds (250ms Stream)", "e3_l3_3", p321_b, (1, 0.5), (0, 0.5))
    p9.add_flow("fl_l3_3_2", "Floating-Point Playhead Seconds", p321_b, p322_b, (1, 0.5), (0, 0.5))
    p9.add_flow("fl_l3_3_3", "Formatted Timecode String (\"01:23\")", p322_b, p323_t, (0.5, 1), (0.5, 0))
    p9.add_flow("fl_l3_3_4", "Active Timecode HUD & Timeline Needle", p323_b, "e2_l3_3", (1, 0.5), (0, 0.5))
    p9.add_flow("fl_l3_3_5", "Pause / Add Comment Keypress Event", "e2_l3_3", p324_b, (0, 0.8), (1, 0.5), [(980, 384), (980, 511)])
    p9.add_flow("fl_l3_3_6", "Current Exact Second & String", p322_b, p324_t, (0.2, 1), (0.5, 0), [(778, 250), (620, 250)])
    p9.add_flow("fl_l3_3_7", "Latched Timestamp & Seconds Snapshot", p324_b, "target_p41", (0, 0.5), (1, 0.5))
    diagrams.append(p9)

    # =========================================================================
    # PAGE 10: LEVEL 3 DFD - PROCESS 4.1 (CAPTURE & COMMIT ANNOTATION)
    # 3-digit numbering: 4.1.1, 4.1.2, 4.1.3, 4.1.4
    # EXACT requested "4.1.2" process designation!
    # =========================================================================
    p10 = DiagramBuilder("p10_l3_p41", "Level 3 DFD - 4.1 (Capture & Commit Annotation)")
    p10.add_title("LEVEL 3 DFD: PROCESS 4.1 (CAPTURE & COMMIT TIMECODED ANNOTATION)", "Gane & Sarson Notation | 3-Digit Decomposition: 4.1.1 to 4.1.4 (Includes 4.1.2)")
    p10.add_boundary("b_l3_4", "Level 3 Boundary: Process 4.1 (Capture & Commit Annotation Pipeline)", 260, 90, 730, 560)
    p10.add_entity("e2_l3_4", "EXTERNAL ENTITY E2", "Client / Reviewer", "(Guest Reviewer)", 40, 140, 160, 80)
    p10.add_entity("e1_l3_4", "EXTERNAL ENTITY E1", "Video Creator / Owner", None, 40, 480, 160, 80)
    d2_l3_4_id, d2_l3_4_nm = p10.add_gs_datastore("d2_l3_4", "D2", "videos", "(Active Review Projects)", 1050, 145)
    d3_l3_4_id, d3_l3_4_nm = p10.add_gs_datastore("d3_l3_4", "D3", "comments", "(Timecoded Annotations)", 1050, 480)
    
    p411_t, p411_b = p10.add_gs_process("p411", "4.1.1", "Ingest Comment Draft &\nAuthor Handle", 300, 145, w=190)
    p412_t, p412_b = p10.add_gs_process("p412", "4.1.2", "Validate Project UUID &\nStatus Context", 750, 145, w=190)
    p413_t, p413_b = p10.add_gs_process("p413", "4.1.3", "Sanitize Text & Associate\nLatched Timecode", 525, 310, w=200)
    p414_t, p414_b = p10.add_gs_process("p414", "4.1.4", "Persist Annotation Record\n& Broadcast Marker Pin", 525, 480, w=200)
    
    # Fully anchored straight horizontal & vertical connectors
    p10.add_flow("fl_l3_4_1", "Comment Text & Author Alias", "e2_l3_4", p411_b, (1, 0.5), (0, 0.5))
    p10.add_flow("fl_l3_4_2", "Video Target UUID", p411_b, p412_b, (1, 0.5), (0, 0.5))
    p10.add_flow("fl_l3_4_3", "Verify Video Existence Query", p412_b, d2_l3_4_id, (1, 0.35), (0, 0.35))
    p10.add_flow("fl_l3_4_4", "Confirmed Video Project Record", d2_l3_4_id, p412_b, (0, 0.75), (1, 0.75))
    p10.add_flow("fl_l3_4_5", "Raw Comment Text Body", p411_b, p413_t, (0.5, 1), (0.3, 0), [(395, 270), (585, 270)])
    p10.add_flow("fl_l3_4_6", "Verified Video Identifier", p412_b, p413_t, (0.3, 1), (0.7, 0), [(807, 270), (665, 270)])
    p10.add_flow("fl_l3_4_7", "Sanitized Annotation Object", p413_b, p414_t, (0.5, 1), (0.5, 0))
    p10.add_flow("fl_l3_4_8", "Write New Comment (UUID, time, text)", p414_b, d3_l3_4_id, (1, 0.5), (0, 0.5))
    p10.add_flow("fl_l3_4_9", "Updated Comment Stream & Marker Pin", p414_b, "e2_l3_4", (0, 0.3), (0.8, 1), [(450, 498), (450, 270), (168, 270)])
    p10.add_flow("fl_l3_4_10", "New Review Note Alert for Creator", p414_b, "e1_l3_4", (0, 0.7), (1, 0.5))
    diagrams.append(p10)

    # Assemble complete MXFILE
    header = """<mxfile host="app.diagrams.net" modified="2026-11-05T21:15:00.000Z" agent="Scrubmark Master DFD Suite (Gane &amp; Sarson)" version="24.0.0" type="device">
"""
    body = "\n".join([d.to_xml() for d in diagrams])
    footer = "\n</mxfile>\n"
    
    return header + body + footer

if __name__ == "__main__":
    content = build_all_diagrams()
    
    dest_files = [
        "public/scrubmark_all_dfd_levels.drawio",
        "public/scrubmark_complete_dfd_suite.drawio",
        "public/scrubmark_context_and_level0_dfd.drawio",
        "public/scrubmark_level3_dfd.drawio"
    ]
    
    for fpath in dest_files:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Successfully generated {fpath} ({len(content)} bytes)")
