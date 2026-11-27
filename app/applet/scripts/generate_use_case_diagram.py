#!/usr/bin/env python3
"""
Scrubmark Use Case Diagram Generator - Draw.io UML Format
Theme: Plain Dark Mode (#000000 background, #18181b fills, #27272a headers, #d4d4d8 borders)
All elements use absolute root parent="1" coordinates for 100% precise arrow snapping.
"""

import html
import os

def escape_xml(s):
    return html.escape(s, quote=True)

def generate_use_case_xml():
    cells = []

    # Title
    t_val = "&lt;b style=&quot;font-size: 16px;&quot;&gt;UML USE CASE DIAGRAM&lt;/b&gt;&lt;br&gt;&lt;span style=&quot;font-size: 12px; color: #a1a1aa;&quot;&gt;Scrubmark: A Centralized Cross-Platform Video Review and Annotation System for Timeless Creations&lt;/span&gt;"
    t_style = "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontColor=#ffffff;"
    cells.append(f'<mxCell id="title" value="{t_val}" style="{t_style}" vertex="1" parent="1"><mxGeometry x="250" y="20" width="850" height="45" as="geometry" /></mxCell>')

    # System Boundary Swimlane
    b_val = "Scrubmark System Boundary"
    b_style = "swimlane;startSize=28;rounded=1;strokeColor=#52525b;strokeWidth=1.5;dashed=1;dashPattern=5 5;fillColor=#09090b;fontColor=#f4f4f5;fontSize=13;fontStyle=1;collapsible=0;"
    cells.append(f'<mxCell id="sys_boundary" value="{escape_xml(b_val)}" style="{b_style}" vertex="1" parent="1"><mxGeometry x="260" y="85" width="840" height="820" as="geometry" /></mxCell>')

    # Subsystem Section Headers inside boundary (visual indicators)
    sec_headers = [
        ("sec1", "SUBSYSTEM 1.0: AUTHENTICATION & ACCOUNT MANAGEMENT", 280, 120, 790, 24),
        ("sec2", "SUBSYSTEM 2.0: VIDEO INGESTION & REVIEW PROJECTS", 280, 310, 790, 24),
        ("sec3", "SUBSYSTEM 3.0: SYNCHRONIZED PLAYBACK & TIMECODES", 280, 510, 790, 24),
        ("sec4", "SUBSYSTEM 4.0: TIMECODED ANNOTATIONS & NOTES", 280, 680, 790, 24),
    ]
    for sid, stitle, sx, sy, sw, sh in sec_headers:
        s_val = f"&lt;b style=&quot;font-size: 10px; color: #71717a;&quot;&gt;{escape_xml(stitle)}&lt;/b&gt;"
        s_style = "text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;"
        cells.append(f'<mxCell id="{sid}" value="{s_val}" style="{s_style}" vertex="1" parent="1"><mxGeometry x="{sx}" y="{sy}" width="{sw}" height="{sh}" as="geometry" /></mxCell>')

    # Actors
    actors = [
        ("actor_creator", "EXTERNAL ACTOR", "Video Creator / Owner", "(Timeless Creations)", 40, 240, 160, 110),
        ("actor_reviewer", "EXTERNAL ACTOR", "Client / Reviewer", "(Guest Reviewer)", 40, 600, 160, 110),
        ("actor_streaming", "SYSTEM ACTOR", "Video Streaming API", "(YouTube / Google Drive)", 1140, 410, 170, 95),
    ]
    
    for aid, atag, aname, asub, ax, ay, aw, ah in actors:
        val = f"&lt;b style=&quot;font-size: 9px; color: #a1a1aa;&quot;&gt;{escape_xml(atag)}&lt;/b&gt;&lt;br&gt;&lt;b style=&quot;font-size: 12px; color: #ffffff;&quot;&gt;{escape_xml(aname)}&lt;/b&gt;"
        if asub:
            val += f"&lt;br&gt;&lt;span style=&quot;font-size: 10px; color: #a1a1aa;&quot;&gt;{escape_xml(asub)}&lt;/span&gt;"
        style = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fillColor=#18181b;strokeColor=#d4d4d8;strokeWidth=2;fontColor=#ffffff;fontSize=11;align=center;"
        if "SYSTEM" in atag:
            style = "rounded=0;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#d4d4d8;strokeWidth=2;fontColor=#ffffff;fontSize=11;align=center;"
        cells.append(f'<mxCell id="{aid}" value="{val}" style="{style}" vertex="1" parent="1"><mxGeometry x="{ax}" y="{ay}" width="{aw}" height="{ah}" as="geometry" /></mxCell>')

    # Use Cases (Ellipses)
    use_cases = [
        # Subsystem 1
        ("uc101", "UC-1.1: Register Creator Account", 300, 150, 210, 60),
        ("uc102", "UC-1.2: Log In to Creator Dashboard", 300, 230, 210, 60),
        ("uc103", "UC-1.3: Manage Session & Logout", 570, 190, 210, 60),
        
        # Subsystem 2
        ("uc201", "UC-2.1: Ingest Video Source URL", 300, 345, 210, 60),
        ("uc202", "UC-2.2: Validate Source & Format Embed", 570, 345, 220, 60),
        ("uc203", "UC-2.3: Generate Shareable Review Link", 840, 345, 220, 60),
        ("uc204", "UC-2.4: View Dashboard & Video Projects", 300, 430, 230, 60),
        
        # Subsystem 3
        ("uc301", "UC-3.1: Mount & Stream Video Player", 840, 545, 220, 60),
        ("uc302", "UC-3.2: Scrub Timeline & Seek Seconds", 300, 545, 220, 60),
        ("uc303", "UC-3.3: Synchronize Playhead Timecode HUD", 570, 545, 230, 60),
        
        # Subsystem 4
        ("uc401", "UC-4.1: Draft & Add Timecoded Annotation", 300, 715, 230, 60),
        ("uc402", "UC-4.2: Latch Playhead Timestamp", 570, 715, 220, 60),
        ("uc403", "UC-4.3: Jump to Annotation Timecode", 300, 805, 230, 60),
        ("uc404", "UC-4.4: Resolve / Unresolve Comment", 570, 805, 220, 60),
    ]

    uc_style = "ellipse;whiteSpace=wrap;html=1;fillColor=#18181b;strokeColor=#e4e4e7;strokeWidth=1.5;fontColor=#f4f4f5;fontSize=11;fontStyle=1;align=center;verticalAlign=middle;"
    for ucid, uclabel, ucx, ucy, ucw, uch in use_cases:
        val = f"&lt;b&gt;{escape_xml(uclabel)}&lt;/b&gt;"
        cells.append(f'<mxCell id="{ucid}" value="{val}" style="{uc_style}" vertex="1" parent="1"><mxGeometry x="{ucx}" y="{ucy}" width="{ucw}" height="{uch}" as="geometry" /></mxCell>')

    # Connections / Associations (Actor -> Use Case)
    actor_links = [
        # Creator Associations
        ("link_c1", "actor_creator", "uc101", (1, 0.3), (0, 0.5)),
        ("link_c2", "actor_creator", "uc102", (1, 0.4), (0, 0.5)),
        ("link_c3", "actor_creator", "uc201", (1, 0.6), (0, 0.5)),
        ("link_c4", "actor_creator", "uc204", (1, 0.8), (0, 0.5)),
        ("link_c5", "actor_creator", "uc404", (0.5, 1), (0, 0.5), [(120, 835)]),

        # Reviewer Associations
        ("link_r1", "actor_reviewer", "uc302", (1, 0.3), (0, 0.5)),
        ("link_r2", "actor_reviewer", "uc401", (1, 0.5), (0, 0.5)),
        ("link_r3", "actor_reviewer", "uc403", (1, 0.8), (0, 0.5)),

        # Streaming API Associations
        ("link_s1", "uc202", "actor_streaming", (1, 0.5), (0, 0.3)),
        ("link_s2", "uc301", "actor_streaming", (1, 0.5), (0, 0.7)),
    ]

    assoc_style = "edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#d4d4d8;strokeWidth=1.5;endArrow=none;endFill=0;fontColor=#ffffff;"
    for lid, src, tgt, exit_p, entry_p, *pts in actor_links:
        st = assoc_style
        if exit_p:
            st += f"exitX={exit_p[0]};exitY={exit_p[1]};exitDx=0;exitDy=0;"
        if entry_p:
            st += f"entryX={entry_p[0]};entryY={entry_p[1]};entryDx=0;entryDy=0;"
        
        pts_xml = ""
        if pts and len(pts) > 0 and len(pts[0]) > 0:
            pts_xml = "<Array as=\"points\">" + "".join([f'<mxPoint x="{px}" y="{py}" />' for px, py in pts[0]]) + "</Array>"
            
        cells.append(f'<mxCell id="{lid}" value="" style="{st}" edge="1" parent="1" source="{src}" target="{tgt}"><mxGeometry relative="1" as="geometry">{pts_xml}</mxGeometry></mxCell>')

    # UML Include / Extend Relationships (Dashed arrows with stereotypes)
    uml_rel = [
        # <<include>> relationships
        ("rel_inc1", "&lt;&lt;include&gt;&gt;", "uc102", "uc103", (1, 0.5), (0, 0.7), [(530, 260), (530, 232)]),
        ("rel_inc2", "&lt;&lt;include&gt;&gt;", "uc201", "uc202", (1, 0.5), (0, 0.5)),
        ("rel_inc3", "&lt;&lt;include&gt;&gt;", "uc202", "uc203", (1, 0.5), (0, 0.5)),
        ("rel_inc4", "&lt;&lt;include&gt;&gt;", "uc302", "uc303", (1, 0.5), (0, 0.5)),
        ("rel_inc5", "&lt;&lt;include&gt;&gt;", "uc303", "uc301", (1, 0.5), (0, 0.5)),
        ("rel_inc6", "&lt;&lt;include&gt;&gt;", "uc401", "uc402", (1, 0.5), (0, 0.5)),
        
        # <<extend>> relationships
        ("rel_ext1", "&lt;&lt;extend&gt;&gt;", "uc403", "uc302", (0.5, 0), (0.5, 1)),
    ]

    inc_style = "edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#a1a1aa;strokeWidth=1.5;dashed=1;dashPattern=4 4;endArrow=open;endSize=8;fontColor=#a1a1aa;fontSize=10;labelBackgroundColor=#18181b;"
    for rid, rlabel, rsrc, rtgt, rexit, rentry, *rpts in uml_rel:
        st = inc_style
        if rexit:
            st += f"exitX={rexit[0]};exitY={rexit[1]};exitDx=0;exitDy=0;"
        if rentry:
            st += f"entryX={rentry[0]};entryY={rentry[1]};entryDx=0;entryDy=0;"
            
        pts_xml = ""
        if rpts and len(rpts) > 0 and len(rpts[0]) > 0:
            pts_xml = "<Array as=\"points\">" + "".join([f'<mxPoint x="{px}" y="{py}" />' for px, py in rpts[0]]) + "</Array>"
            
        cells.append(f'<mxCell id="{rid}" value="{rlabel}" style="{st}" edge="1" parent="1" source="{rsrc}" target="{rtgt}"><mxGeometry relative="1" as="geometry">{pts_xml}</mxGeometry></mxCell>')

    cells_xml = "\n        ".join(cells)
    mxfile = f"""<mxfile host="app.diagrams.net" modified="2026-11-09T20:00:00.000Z" agent="Scrubmark UML Use Case Generator" version="24.0.0" type="device">
  <diagram id="use_case_diagram" name="UML Use Case Diagram">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1400" pageHeight="950" background="#000000" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        {cells_xml}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""
    return mxfile

if __name__ == "__main__":
    content = generate_use_case_xml()
    out_file = "public/scrubmark_use_case_diagram.drawio"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully generated {out_file} ({len(content)} bytes)")
