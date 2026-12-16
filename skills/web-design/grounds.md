# Grounds

The ground is the colour and surface everything sits on. Generated pages default to white, near-black or cream, and cream has become the "less AI" default. Take the ground from the subject's world instead (brief step 1c), then find the closest entry to start from. The values are starting points in OKLCH. Adjust the hue to the real object and record the id in the history.

Alphabetical. The order means nothing.

| id | From the world of | Starting ground | Type on it | Texture, in code only |
| --- | --- | --- | --- | --- |
| `brick-dust` | Terraces, mills, kilns, warehouses | `oklch(0.52 0.11 38)` deep, or `0.9 0.03 45` light dust | Off-white or near-black | Faint mortar grid via a repeating gradient at 3–4% |
| `canvas-tarp` | Markets, festivals, removals, boats | `oklch(0.42 0.06 150)` olive tarp | Warm white | Weave via two crossed repeating gradients at 2% |
| `chalk-slate` | Classrooms, menus, pubs, quarries | `oklch(0.26 0.015 250)` | Chalk white, one coloured chalk accent | Smudge noise via SVG turbulence, opacity under 0.05 |
| `clinic-cool` | Healthcare, labs, dental, clean manufacturing | `oklch(0.97 0.008 230)` cool white, not pure | Deep blue-grey ink | None; precision is the material |
| `concrete-day` | Construction, architecture, car parks, brutalist venues | `oklch(0.78 0.006 250)` | Near-black | Aggregate speckle, very fine, under 4% |
| `forest-shade` | Walks, outdoor gear, timber, estates | `oklch(0.3 0.04 155)` | Pale lichen green-white | None, or a photo as the ground |
| `hi-vis` | Logistics, rail, road crews, warehouses | `oklch(0.88 0.18 110)` used in one band, not everywhere | Near-black | Reflective-stripe diagonal in one place only |
| `kitchen-steel` | Commercial kitchens, engineering, fabrication | `oklch(0.7 0.01 240)` | Near-black | Brushed lines: a horizontal repeating gradient at 3% |
| `night-road` | Driving, delivery, nightlife, late shifts | `oklch(0.18 0.03 265)` blue-black | Sodium-lamp amber or white | None; light comes from the photos |
| `paint-from-product` | Any physical product with a strong colour | The product's own colour, sampled and darkened or lightened | Whichever reaches 4.5:1 | None; the product is the texture |
| `paper-kraft` | Packaging, post, makers, zero-waste shops | `oklch(0.72 0.06 70)` brown, not cream | Near-black | Fibre noise under 4% |
| `photo-ground` | Any subject with one excellent photo | The photo itself, with a scrim on the text side only | White on the scrim | The photo |
| `pool-water` | Leisure centres, swim schools, spas, coast | `oklch(0.75 0.09 210)` | Deep navy | Caustic light via a slow, soft radial gradient (paused under reduced motion) |
| `screen-dark` | Software, dashboards, developer tools | `oklch(0.2 0.01 260)` | Tinted ramp (ui-polish §4) | None |
| `sports-pitch` | Clubs, coaching, groundsmen, schools | `oklch(0.48 0.12 145)` | White line-marking type | Mown stripes, very subtle, in wide bands |
| `wet-slate` | Roofing, coast, Welsh and Lakes businesses, rainy cities | `oklch(0.36 0.02 240)` | Pale grey-white | Faint sheen via a gradient, no noise |

Rules:
- **Cream, beige and off-white grounds** are used only when the world literally is that colour (a dairy, unbleached linen), and the history must show you haven't used one in the last five builds.
- **Texture comes from code** (gradients, SVG turbulence), never baked into images. Keep it under about 5% so text stays crisp.
- **Check contrast** for body text on the ground (4.5:1) before anything else.
- **One ground per page,** plus tints of it for surfaces. A section colour shift is a deliberate pattern (`colour-shift`), not a habit.
