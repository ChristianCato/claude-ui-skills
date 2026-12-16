# Type pairings

Choose type from the lettering in the subject's world (brief step 1c), then find the closest pairing here. Brand fonts always come first. All of these are free on Google Fonts. Record the id in the history.

**Overused by generated sites, so avoid them as defaults:** Inter, Geist, Space Grotesk, Poppins, Montserrat, Manrope, Outfit, Plus Jakarta Sans, DM Sans with DM Serif, Playfair Display with Lato, Fraunces, Instrument Serif, Syne, Unbounded, Cormorant. Each is fine when a fact demands it; none is a safe pick.

Alphabetical. The order means nothing.

| id | Display | Body | Character | Suits | Watch out |
| --- | --- | --- | --- | --- | --- |
| `bodoni-jost` | Bodoni Moda | Jost | High-contrast fashion serif over a geometric sans | Fashion, beauty, perfume, galleries | Thin hairlines vanish under 24px; set display large |
| `civic-condensed` | Big Shoulders Display | Public Sans | Tall, condensed, municipal, like a stadium board | Sport, events, transport, city services, warehouses | Needs short words; long headlines become a wall |
| `franklin-news` | Libre Franklin (heavy) | Libre Franklin | American gothic newspaper headline, plain and loud | News-like campaigns, appeals, unions, public notices | Easy to look generic if the layout is generic |
| `garamond-karla` | EB Garamond | Karla | Old-style book serif with a quirky sans | Publishers, heritage, distilleries, solicitors with warmth | Looks antique if everything is centred |
| `grotesk-archivo` | Archivo (Expanded or Condensed widths) | Archivo | One family at several widths, like van livery and site signage | Trades, logistics, construction, recruitment for industrial roles | Pick one width for display and stick to it |
| `hyperlegible` | Atkinson Hyperlegible Next (bold) | Atkinson Hyperlegible Next | Designed for low vision; open and unambiguous | Public sector, health, broad-audience recruitment, older audiences | Pair with strong layout; the face itself is quiet |
| `ledger-mono` | Courier Prime (display only) | Work Sans | Typed docket, receipts, forms | Logistics, delivery, recruitment "offer letter" moments, archives | Mono only for the display or data role, never body |
| `literata-solo` | Literata (display optical size) | Literata | One serif family, bookish and calm | Long reads, charities, education, letters | Needs real writing; it shows off thin copy |
| `plex-tech` | IBM Plex Sans (display) | IBM Plex Sans + Plex Mono for figures | Engineered, honest, numbers line up | Engineering, energy, data, B2B tools | Mono for figures and code only |
| `red-hat` | Red Hat Display | Red Hat Text | Friendly geometric with real text optical sizes | Apps, consumer services, healthcare apps | Light weights look cheap; use 500+ for display |
| `schibsted` | Schibsted Grotesk | Schibsted Grotesk | Nordic newspaper grotesk, sturdy and plain | Swiss-grid sites, agencies, editorial products | Relies on grid and scale; weak layouts look flat |
| `slab-zilla` | Zilla Slab | Public Sans | Slab serif with a workwear feel | Outdoor, hardware, food producers, trade counters | Slabs get clunky in long headlines; keep them short |
| `spectral-chivo` | Spectral | Chivo | Screen-first serif with a sturdy grotesk | Consultancies, law, architecture, research | Keep Spectral at 400–500 |
| `variable-bricolage` | Bricolage Grotesque (large optical size) | Hanken Grotesk | Ink-trap quirk at display size, calm at text size | Studios, food, independent shops, creative agencies | Becoming common; check the history before using |
| `wedge-young` | Young Serif | Work Sans | Chunky, friendly old-style display | Bakeries, cafes, food, children's services, craft | Single weight; hierarchy must come from size |

Rules:
- **One display face and one body face.** A third only for figures (mono) when there's real data.
- **Five text styles at most** (ui-polish §5), all defined before building.
- **Load only the weights you use**, with `display=swap` and a size-adjusted fallback (ui-speed §3).
- **Open-source display faces with more character** (Use & Modify) are welcome for one display role. Check the licence and self-host them.
