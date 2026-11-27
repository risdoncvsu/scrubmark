#!/usr/bin/env python3
"""
Scrubmark UML Use Case Diagram Generator
Strictly follows CVSU CEIT INSY55 Lecture 5 (UML Part 1: Use Case Diagram) guidelines:
- Page 1 (Dark Mode - Human Actors Only): Strictly human user roles (Video Creator, Client / Reviewer)
  matching Slide 24 ("shows who uses the system and what they can do with it") & Slide 30 layout.
- Page 2 (Light Academic - Human Actors Only): Same human-only layout in classic black-on-white academic style.
- Page 3 (With Secondary System Actor): Optional version that includes Video Streaming Platform on the right.
"""

import html


def escape_xml(s):
    return html.escape(s, quote=True)


def build_ucd_page(diag_id, page_name, dark_mode=True, include_system_actor=False):
    bg = "#000000" if dark_mode else "#ffffff"
    title_color = "#ffffff" if dark_mode else "#0f172a"
    sub_color = "#a1a1aa" if dark_mode else "#475569"

    boundary_fill = "#09090b" if dark_mode else "#f8fafc"
    boundary_stroke = "#e4e4e7" if dark_mode else "#1e293b"
    boundary_text = "#ffffff" if dark_mode else "#0f172a"

    actor_fill = "#18181b" if dark_mode else "#ffffff"
    actor_stroke = "#e4e4e7" if dark_mode else "#0f172a"
    actor_text = "#ffffff" if dark_mode else "#0f172a"

    uc_fill = "#18181b" if dark_mode else "#ffffff"
    uc_stroke = "#e4e4e7" if dark_mode else "#0f172a"
    uc_text = "#f4f4f5" if dark_mode else "#0f172a"

    line_stroke = "#d4d4d8" if dark_mode else "#1e293b"
    rel_stroke = "#a1a1aa" if dark_mode else "#334155"
    label_bg = "#09090b" if dark_mode else "#f8fafc"

    note_fill = "#18181b" if dark_mode else "#fef9c3"
    note_stroke = "#a1a1aa" if dark_mode else "#ca8a04"
    note_text = "#e4e4e7" if dark_mode else "#1e293b"

    cells = []

    # 1. Diagram Header Title (Outside System Boundary)
    title_html = (
        f'&lt;b style=&quot;font-size: 16px; color: {title_color};&quot;&gt;UML USE CASE DIAGRAM&lt;/b&gt;&lt;br&gt;'
        f'&lt;span style=&quot;font-size: 12px; color: {sub_color};&quot;&gt;'
        f'Scrubmark: A Centralized Cross-Platform Video Review and Annotation System for Timeless Creations'
        f'&lt;/span&gt;'
    )
    cells.append(
        f'<mxCell id="{diag_id}_title" value="{title_html}" '
        f'style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;" '
        f'vertex="1" parent="1"><mxGeometry x="250" y="15" width="900" height="45" as="geometry" /></mxCell>'
    )

    # 2. System Boundary (Solid Rectangle per Slide 26, 30, 31)
    sys_title = (
        f'&lt;b style=&quot;font-size: 14px; color: {boundary_text};&quot;&gt;'
        f'Scrubmark Video Review &amp;amp; Annotation System&lt;/b&gt;'
    )
    cells.append(
        f'<mxCell id="{diag_id}_boundary" value="{sys_title}" '
        f'style="rounded=0;whiteSpace=wrap;html=1;fillColor={boundary_fill};strokeColor={boundary_stroke};'
        f'strokeWidth=2;verticalAlign=top;align=center;spacingTop=12;" '
        f'vertex="1" parent="1"><mxGeometry x="260" y="75" width="840" height="740" as="geometry" /></mxCell>'
    )

    # 3. Actors (Standard Stick Figures outside System Boundary per Slide 26, 30, 31)
    if include_system_actor:
        actors = [
            ("actor_creator", "Video Creator\n(Project Owner)", 95, 290, 45, 90),
            ("actor_reviewer", "Client / Reviewer\n(Guest Reviewer)", 95, 620, 45, 90),
            ("actor_platform", "Video Streaming Platform\n(YouTube / Google Drive)", 1220, 390, 45, 90),
        ]
    else:
        # Human-Only Actors (Left: Video Creator, Left Bottom: Client / Reviewer)
        actors = [
            ("actor_creator", "Video Creator\n(Project Owner)", 95, 290, 45, 90),
            ("actor_reviewer", "Client / Reviewer\n(Guest Reviewer)", 95, 620, 45, 90),
        ]

    for aid, alabel, ax, ay, aw, ah in actors:
        cid = f"{diag_id}_{aid}"
        val = f'&lt;b&gt;{escape_xml(alabel).replace(chr(10), "&lt;br&gt;")}&lt;/b&gt;'
        style = (
            f"shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;"
            f"fillColor={actor_fill};strokeColor={actor_stroke};strokeWidth=2;fontColor={actor_text};"
            f"fontSize=12;align=center;labelBackgroundColor={bg};"
        )
        cells.append(
            f'<mxCell id="{cid}" value="{val}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{ax}" y="{ay}" width="{aw}" height="{ah}" as="geometry" /></mxCell>'
        )

    # 4. Use Cases (Ellipses inside System Boundary)
    use_cases = [
        # Row 1 (y = 125) - Creator
        ("uc_register", "Register Account", 330, 125, 220, 55),
        # Row 2 (y = 205) - Creator
        ("uc_login", "Login", 330, 205, 220, 55),
        ("uc_verify_pw", "Verify Password Hash", 780, 205, 230, 55),
        # Row 3 (y = 285) - Creator
        ("uc_upload", "Ingest Video Project", 330, 285, 220, 55),
        ("uc_validate_url", "Validate Video Link", 780, 285, 230, 55),
        # Row 4 (y = 365) - Creator
        ("uc_dashboard", "Manage Project Dashboard", 330, 365, 220, 55),
        ("uc_share_link", "Generate Shareable Review Link", 780, 365, 230, 55),
        # Row 5 (y = 445) - Creator
        ("uc_resolve", "Resolve Review Comment", 330, 445, 220, 55),
        # Row 6 (y = 525) - Shared (Creator & Reviewer)
        ("uc_play_scrub", "Watch & Scrub Video", 330, 525, 220, 55),
        ("uc_sync_time", "Synchronize Frame Timecode", 780, 525, 230, 55),
        # Row 7 (y = 640) - Reviewer
        ("uc_jump_time", "Jump to Comment Timecode", 330, 640, 220, 55),
        # Row 8 (y = 725) - Reviewer
        ("uc_add_comment", "Submit Timecoded Comment", 330, 725, 220, 55),
        ("uc_latch_time", "Latch Playhead Timestamp", 780, 725, 230, 55),
    ]

    for ucid, uclabel, ux, uy, uw, uh in use_cases:
        cid = f"{diag_id}_{ucid}"
        val = f'&lt;b&gt;{escape_xml(uclabel)}&lt;/b&gt;'
        style = (
            f"ellipse;whiteSpace=wrap;html=1;fillColor={uc_fill};strokeColor={uc_stroke};"
            f"strokeWidth=2;fontColor={uc_text};fontSize=12;align=center;verticalAlign=middle;"
        )
        cells.append(
            f'<mxCell id="{cid}" value="{val}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{ux}" y="{uy}" width="{uw}" height="{uh}" as="geometry" /></mxCell>'
        )

    # 5. Condition Note for <<extend>> (Per Slide 33 & Slide 34)
    note_id = f"{diag_id}_note_jump"
    note_val = "Condition: Reviewer clicks a\ntimestamp badge in the comment list"
    note_style = (
        f"shape=note;whiteSpace=wrap;html=1;size=14;verticalAlign=middle;align=center;"
        f"fillColor={note_fill};strokeColor={note_stroke};strokeWidth=1.5;fontColor={note_text};fontSize=10;"
    )
    cells.append(
        f'<mxCell id="{note_id}" value="{escape_xml(note_val).replace(chr(10), "&lt;br&gt;")}" '
        f'style="{note_style}" vertex="1" parent="1">'
        f'<mxGeometry x="780" y="640" width="230" height="55" as="geometry" /></mxCell>'
    )

    # 6. Solid Association Lines (Actor <-> Use Case, Straight Non-Crossing Lines)
    associations = [
        ("assoc_c1", "actor_creator", "uc_register", (1, 0.35), (0, 0.5)),
        ("assoc_c2", "actor_creator", "uc_login", (1, 0.35), (0, 0.5)),
        ("assoc_c3", "actor_creator", "uc_upload", (1, 0.35), (0, 0.5)),
        ("assoc_c4", "actor_creator", "uc_dashboard", (1, 0.35), (0, 0.5)),
        ("assoc_c5", "actor_creator", "uc_resolve", (1, 0.35), (0, 0.5)),
        ("assoc_c6", "actor_creator", "uc_play_scrub", (1, 0.35), (0, 0.35)),

        ("assoc_r1", "actor_reviewer", "uc_play_scrub", (1, 0.35), (0, 0.65)),
        ("assoc_r2", "actor_reviewer", "uc_jump_time", (1, 0.35), (0, 0.5)),
        ("assoc_r3", "actor_reviewer", "uc_add_comment", (1, 0.35), (0, 0.5)),
    ]

    if include_system_actor:
        associations.extend([
            ("assoc_p1", "actor_platform", "uc_validate_url", (0, 0.35), (1, 0.5)),
            ("assoc_p2", "actor_platform", "uc_sync_time", (0, 0.35), (1, 0.5)),
        ])

    for aid, src, tgt, exit_pt, entry_pt in associations:
        cid = f"{diag_id}_{aid}"
        src_id = f"{diag_id}_{src}"
        tgt_id = f"{diag_id}_{tgt}"
        style = (
            f"endArrow=none;html=1;rounded=0;strokeColor={line_stroke};strokeWidth=1.5;"
            f"exitX={exit_pt[0]};exitY={exit_pt[1]};exitDx=0;exitDy=0;exitPerimeter=0;"
            f"entryX={entry_pt[0]};entryY={entry_pt[1]};entryDx=0;entryDy=0;"
        )
        cells.append(
            f'<mxCell id="{cid}" value="" style="{style}" edge="1" parent="1" '
            f'source="{src_id}" target="{tgt_id}"><mxGeometry relative="1" as="geometry" /></mxCell>'
        )

    # 7. <<include>> and <<extend>> Relationships
    relationships = [
        ("rel_inc_login", "&lt;&lt;include&gt;&gt;", "uc_login", "uc_verify_pw", (1, 0.5), (0, 0.5)),
        ("rel_inc_upload", "&lt;&lt;include&gt;&gt;", "uc_upload", "uc_validate_url", (1, 0.5), (0, 0.5)),
        ("rel_inc_dash", "&lt;&lt;include&gt;&gt;", "uc_dashboard", "uc_share_link", (1, 0.5), (0, 0.5)),
        ("rel_inc_play", "&lt;&lt;include&gt;&gt;", "uc_play_scrub", "uc_sync_time", (1, 0.5), (0, 0.5)),
        ("rel_inc_comment", "&lt;&lt;include&gt;&gt;", "uc_add_comment", "uc_latch_time", (1, 0.5), (0, 0.5)),
        ("rel_ext_jump", "&lt;&lt;extend&gt;&gt;", "uc_jump_time", "uc_play_scrub", (0.5, 0), (0.5, 1)),
    ]

    for rid, rlabel, src, tgt, exit_pt, entry_pt in relationships:
        cid = f"{diag_id}_{rid}"
        src_id = f"{diag_id}_{src}"
        tgt_id = f"{diag_id}_{tgt}"
        style = (
            f"endArrow=open;endSize=10;dashed=1;dashPattern=6 4;html=1;rounded=0;"
            f"strokeColor={rel_stroke};strokeWidth=1.5;fontColor={actor_text};fontSize=11;"
            f"labelBackgroundColor={label_bg};"
            f"exitX={exit_pt[0]};exitY={exit_pt[1]};exitDx=0;exitDy=0;"
            f"entryX={entry_pt[0]};entryY={entry_pt[1]};entryDx=0;entryDy=0;"
        )
        cells.append(
            f'<mxCell id="{cid}" value="{rlabel}" style="{style}" edge="1" parent="1" '
            f'source="{src_id}" target="{tgt_id}"><mxGeometry relative="1" as="geometry" /></mxCell>'
        )

    note_link_style = (
        f"endArrow=none;dashed=1;dashPattern=4 4;html=1;rounded=0;"
        f"strokeColor={note_stroke};strokeWidth=1.5;"
        f"exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;"
    )
    cells.append(
        f'<mxCell id="{diag_id}_note_link" value="" style="{note_link_style}" edge="1" parent="1" '
        f'source="{note_id}" target="{diag_id}_uc_jump_time"><mxGeometry relative="1" as="geometry" /></mxCell>'
    )

    cells_xml = "\n        ".join(cells)
    return f"""  <diagram id="{diag_id}" name="{escape_xml(page_name)}">
    <mxGraphModel dx="1250" dy="850" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1400" pageHeight="900" background="{bg}" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        {cells_xml}
      </root>
    </mxGraphModel>
  </diagram>"""


def main():
    page_dark_human = build_ucd_page("ucd_human_dark", "1. Use Case Diagram (Human Users Only - Dark)", dark_mode=True, include_system_actor=False)
    page_light_human = build_ucd_page("ucd_human_light", "2. Use Case Diagram (Human Users Only - Light)", dark_mode=False, include_system_actor=False)
    page_dark_sys = build_ucd_page("ucd_sys_dark", "3. Optional: With Secondary System Actor", dark_mode=True, include_system_actor=True)

    mxfile = f"""<mxfile host="app.diagrams.net" modified="2026-11-11T00:25:00.000Z" agent="Scrubmark CVSU Lecture 5 UML Use Case Generator" version="24.0.0" type="device">
{page_dark_human}
{page_light_human}
{page_dark_sys}
</mxfile>
"""
    out_path = "public/scrubmark_use_case_diagram.drawio"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(mxfile)
    print(f"Generated {out_path} ({len(mxfile)} bytes)")


if __name__ == "__main__":
    main()
