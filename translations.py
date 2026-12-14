# Übersetzungen der Website. Deutsch ist die Hauptsprache und steht in content.py;
# hier stehen nur Englisch (en) und Spanisch (es). Projekte werden über ihren "slug" zugeordnet,
# Bildunterschriften ("captions") in derselben Reihenfolge wie die Medien in content.py.
# Fehlt eine Übersetzung, bricht `python3 build.py` mit einer Meldung ab.

LANGS = ["de", "en", "es"]            # Reihenfolge im Sprachumschalter; die erste ist die Hauptsprache
PREFIX = {"de": "", "en": "en/", "es": "es/"}
LOCALE = {"de": "de_DE", "en": "en_US", "es": "es_ES"}
LANG_NAME = {"de": "Deutsch", "en": "English", "es": "Español"}

# Kurze Texte der Benutzeroberfläche
UI = {
    "skip":          {"de": "Zum Inhalt springen", "en": "Skip to content", "es": "Saltar al contenido"},
    "home":          {"de": "Startseite", "en": "Home", "es": "Inicio"},
    "main_menu":     {"de": "Hauptmenü", "en": "Main menu", "es": "Menú principal"},
    "work":          {"de": "Arbeiten", "en": "Work", "es": "Proyectos"},
    "branding":      {"de": "Branding", "en": "Branding", "es": "Branding"},
    "social":        {"de": "Social Media", "en": "Social media", "es": "Redes sociales"},
    "about":         {"de": "Über mich", "en": "About", "es": "Sobre mí"},
    "contact":       {"de": "Kontakt", "en": "Contact", "es": "Contacto"},
    "skills":        {"de": "Kompetenzen", "en": "Skills", "es": "Competencias"},
    "menu_open":     {"de": "Menü öffnen", "en": "Open menu", "es": "Abrir menú"},
    "menu_close":    {"de": "Menü schließen", "en": "Close menu", "es": "Cerrar menú"},
    "language":      {"de": "Sprache", "en": "Language", "es": "Idioma"},
    "view_project":  {"de": "Projekt ansehen", "en": "View project", "es": "Ver proyecto"},
    "all_projects":  {"de": "Alle Projekte ansehen", "en": "View all projects", "es": "Ver todos los proyectos"},
    "show":          {"de": "{} zeigen", "en": "Show {}", "es": "Mostrar {}"},
    "carousel":      {"de": "Karussell", "en": "Carousel", "es": "Carrusel"},
    "featured":      {"de": "Ausgewählte Projekte", "en": "Selected projects", "es": "Proyectos destacados"},
    "pause":         {"de": "Automatischen Wechsel pausieren", "en": "Pause automatic rotation",
                      "es": "Pausar el cambio automático"},
    "play":          {"de": "Automatischen Wechsel starten", "en": "Start automatic rotation",
                      "es": "Reanudar el cambio automático"},
    "skills_h":      {"de": ("Kompetenzen", "Was ich mitbringe."), "en": ("Skills", "What I bring."),
                      "es": ("Competencias", "Lo que aporto.")},
    "tools":         {"de": "Meine Tools", "en": "My tools", "es": "Mis herramientas"},
    "about_h":       {"de": ("Über mich", "Design mit Liebe zum Detail."),
                      "en": ("About me", "Design with an eye for detail."),
                      "es": ("Sobre mí", "Diseño con atención al detalle.")},
    "portrait":      {"de": "Porträt von Ernesto Carrera", "en": "Portrait of Ernesto Carrera",
                      "es": "Retrato de Ernesto Carrera"},
    "role":          {"de": "Grafikdesigner", "en": "Graphic designer", "es": "Diseñador gráfico"},
    "projects_h":    {"de": ("Meine", "Arbeiten"), "en": ("My", "work"), "es": ("Mis", "proyectos")},
    "projects_lead": {"de": "Eine Auswahl meiner Projekte aus Außenwerbung, Bewegtbild, Branding und KI.",
                      "en": "A selection of my work in outdoor advertising, motion design, branding and AI.",
                      "es": "Una selección de mis proyectos de publicidad exterior, motion design, branding e IA."},
    "client":        {"de": "Kunde", "en": "Client", "es": "Cliente"},
    "year":          {"de": "Jahr", "en": "Year", "es": "Año"},
    "my_role":       {"de": "Meine Aufgaben", "en": "My role", "es": "Mi trabajo"},
    "more_h":        {"de": ("Weitere", "Projekte"), "en": ("More", "projects"), "es": ("Más", "proyectos")},
    "title_suffix":  {"de": "Grafikdesigner", "en": "Graphic designer", "es": "Diseñador gráfico"},
    "email":         {"de": "E-Mail", "en": "Email", "es": "Correo"},
    "social_label":  {"de": "Social Media", "en": "Social media", "es": "Redes sociales"},
    "menu":          {"de": "Menü", "en": "Menu", "es": "Menú"},
    "legal":         {"de": "Rechtliches", "en": "Legal", "es": "Legal"},
    "impressum":     {"de": "Impressum", "en": "Legal notice (German)", "es": "Aviso legal (alemán)"},
    "privacy":       {"de": "Datenschutz", "en": "Privacy policy (German)", "es": "Privacidad (alemán)"},
}

TR = {
    "en": {
        "site": {
            "title": "Ernesto Carrera | Graphic Designer, Motion Designer and Video Editor",
            "description": "Portfolio of Ernesto Carrera, graphic designer, motion designer and video editor: "
                           "outdoor advertising, brand identity, motion design and AI projects.",
            "available": "Available from February 2027",
        },
        "hero": {
            "title": "Graphic design<br>that convinces.",
            "text": "Strategic design for print, digital and motion – from the first idea to the final result.",
            "cta": "Get in touch",
        },
        "services": ["Outdoor advertising & POP", "Brand identity", "Editorial & flyer design",
                     "Social media design", "Motion design", "Packaging design (3D)", "Creative consulting"],
        "about": [
            "I love making ideas tangible through design. What started as a hobby became my calling when I "
            "discovered that design can do more than look good – it can also work better.",
            "My focus is on brand identity, outdoor advertising and motion design – from the first sketch to the "
            "finished result on site. Whether it’s a poster, a roll-up or a short video: my goal is design that "
            "doesn’t just look good, but really reaches people.",
            "I’m a bit of a perfectionist when it comes to the small things, because that’s what good design is "
            "about for me. This attention to detail helps me build strong relationships with my clients – they "
            "know I treat their project with the same care as my own.",
        ],
        "footer": {"before": "Let’s", "words": ["create", "design", "build"], "after": "something great together."},
        "groups": {
            "projekte": ("Selected", "work"),
            "branding": ("Branding", "Brands with character."),
            "social-media": ("Social media", "Posts that perform."),
            "ki": ("AI projects", "Experiments with AI."),
        },
        "projects": {
            "hermanos-morales": {
                "category": "Brand identity",
                "title": "Hermanos Morales 88 — Brand identity",
                "heading": "Hermanos Morales 88<br>— Brand identity",
                "text": [
                    "Visual identity for Hermanos Morales 88, a family business for cold cuts and deli products. "
                    "The logo combines the initials HM with a slice of cheese – instantly recognizable and with a wink.",
                    "From the first sketch to the applications: packaging labels, delivery backpack, apron, billboard "
                    "and business cards. The warm palette of red, orange and yellow whets the appetite, while the "
                    "typography (Gilroy and Fritch) gives the brand a bold, down-to-earth look.",
                ],
                "services": ["Logo design", "Brand identity", "Packaging", "Outdoor advertising"],
                "link": "View on Behance",
                "captions": ["The complete brand presentation: sketches, logo variations, color palette, "
                             "typography and applications."],
            },
            "maximus-detailing": {
                "category": "Brand identity",
                "title": "Maximus Detailing — Brand identity",
                "heading": "Maximus Detailing<br>— Brand identity",
                "text": [
                    "Brand identity for Maximus Detailing, a professional car detailing service. At its heart is an "
                    "M and A monogram reminiscent of classic crests, conveying a sense of quality.",
                    "The system includes a wordmark, monogram and emblem and was applied to vehicle wraps, team "
                    "shirts, caps and business cards. Mint green combined with black and grey, plus Gilroy and "
                    "Source Serif for a contrast between modern and elegant.",
                ],
                "services": ["Logo design", "Brand identity", "Vehicle wrap", "Merchandise"],
                "link": "View on Behance",
                "captions": ["The complete brand presentation: logo system, vehicle wrap, apparel, typography, "
                             "colors and business cards."],
            },
            "braunis": {
                "category": "Brand identity & packaging",
                "title": "Braunis — Brand identity",
                "heading": "Braunis<br>— Brand identity",
                "text": [
                    "A playful brand identity for Braunis, a small brownie brand. At its heart is a smiling face "
                    "that appears in different expressions and gives the brand its personality.",
                    "The character grows into a pattern, stickers, brownie boxes and paper bags. The palette of "
                    "purple, lilac, sand and mint deliberately stands out from the usual brown, while Gilroy and a "
                    "rounded display typeface underline the friendly tone.",
                ],
                "services": ["Logo design", "Brand identity", "Packaging design", "Illustration"],
                "link": "View on Behance",
                "captions": ["The complete brand presentation: logo, pattern, packaging, stickers, color palette "
                             "and typography."],
            },
            "pb-travel": {
                "category": "Brand identity",
                "title": "PB Travel — Brand identity",
                "heading": "PB Travel<br>— Brand identity",
                "text": [
                    "Logo and visual identity for the travel agency PB Travel. The brief: red and white, modern and "
                    "easy to apply.",
                    "The first sketches led to a compact wordmark in which the p and b merge into one sign. It comes "
                    "with positive and negative versions, a reduced symbol, color palette, typography (Gilroy and "
                    "Montserrat) and applications such as an illuminated sign, website and business cards.",
                ],
                "services": ["Logo design", "Brand identity", "Presentation"],
                "captions": ["The complete brand presentation: sketches, logo variations, color palette, "
                             "typography and applications."],
            },
            "oktan": {
                "category": "AI commercial (spec ad)",
                "title": "OKTAN Energy Drink — AI commercial",
                "heading": "OKTAN Energy Drink<br>— AI commercial",
                "client": "Personal project (spec ad)",
                "text": [
                    "A fictional commercial for the energy drink OKTAN – a so-called spec ad, made entirely with AI. "
                    "The story takes place at a fitness competition in an arena: the start, the stations, packed "
                    "stands – and the can as the reward at the end, with the four flavors lime, blueberry, cherry "
                    "and cassis.",
                    "My process: with Claude Code I built a 3D blockout in Blender – the arena, camera moves and the "
                    "timing of every scene. That blockout served as the template for the AI: with Higgsfield "
                    "(Seedance 2.5) I generated the realistic footage from it. I did the editing and sound in "
                    "Premiere Pro.",
                ],
                "services": ["Artificial intelligence", "AI video", "3D blockout (Blender)", "Video editing"],
                "captions": [
                    "The finished spot in landscape format: from the start in the arena to the staging of the four flavors.",
                    "Vertical social media version: the Blender blockout on top, the AI result (Seedance 2.5) below – "
                    "showing the path from 3D draft to final image.",
                ],
            },
            "ki-experimente": {
                "name": "AI Experiments",
                "category": "Higgsfield & AI video",
                "title": "AI Experiments — Higgsfield & AI video",
                "heading": "AI Experiments<br>— Higgsfield & AI video",
                "client": "Personal project",
                "text": [
                    "Short experiments in which I try out new AI tools and test their limits – from replacing a "
                    "person in real footage to transitions between the digital and the real world.",
                    "Both clips were made with Higgsfield: one with Genjutsu based on a real video, the other as an "
                    "FPV camera flight that travels from a glowing digital landscape into a real scene at a "
                    "mountain lake.",
                ],
                "services": ["Artificial intelligence", "AI video", "Higgsfield Genjutsu"],
                "captions": [
                    "Before/after: the original footage on the left, the AI version made with Higgsfield Genjutsu "
                    "on the right. The person was replaced, while camera movement, lighting and perspective stay intact.",
                    "Vertical FPV camera flight: a digital neon landscape turns into a real scene at a mountain lake "
                    "mid-flight.",
                ],
            },
            "repuestos-guaicaipuro": {
                "category": "Social media design",
                "title": "Repuestos Guaicaipuro — Social media design",
                "heading": "Repuestos Guaicaipuro<br>— Social media",
                "text": [
                    "Social media posts for Repuestos Guaicaipuro, a car parts retailer in Venezuela. The goal was "
                    "to make a rather technical product range approachable and engaging.",
                    "Alongside clear product posts, I developed interactive formats – puzzles, quizzes and polls that "
                    "invite people to comment – as well as emotional posts around Father’s Day.",
                ],
                "services": ["Social media design", "Content formats", "Photo editing", "Campaigns"],
                "captions": [
                    "Product posts: spare parts cut out and clearly staged, with vehicle model and brand.",
                    "Interactive formats: car-themed puzzles, quizzes and polls that get the community involved.",
                    "Emotional posts around Father’s Day: small moments between parents and children around the car.",
                ],
            },
            "suplementos-val": {
                "category": "Social media design",
                "title": "Suplementos VAL — Social media design",
                "heading": "Suplementos VAL<br>— Social media",
                "text": [
                    "Social media posts for Suplementos VAL, a sports nutrition retailer, for the launch of the "
                    "Applied Nutrition brand in its range.",
                    "For each product group – protein, weight gainers, creatine, pre-workout, multivitamins and "
                    "testosterone boosters – I designed a post within the same system: a clear message at the top, "
                    "products with serving sizes, consistently in the brand colors.",
                ],
                "services": ["Social media design", "Product communication", "Layout system"],
                "captions": [
                    "Announcement post: Applied Nutrition is now available.",
                    "Product series: one consistent layout for every category, so the feed looks all of a piece.",
                ],
            },
            "suplementos-fitness-vip": {
                "category": "Social media design",
                "title": "Suplementos Fitness VIP — Social media design",
                "heading": "Suplementos Fitness VIP<br>— Social media",
                "text": [
                    "Social media posts for Suplementos Fitness VIP, a sports nutrition distributor. The style is "
                    "deliberately loud and energetic – made for a gym audience.",
                    "The posts accompany a new brand in the range, promote product bundles and invite interaction "
                    "with direct product comparisons.",
                ],
                "services": ["Social media design", "Product communication", "Photo editing"],
                "captions": ["Brand launch, bundle offer, product comparison and product post."],
            },
            "der-ritter": {
                "category": "AI short film",
                "title": "Der Ritter — AI short film",
                "heading": "Der Ritter<br>— AI short film",
                "text": [
                    "A short AI film about a knight: in golden evening light he arrives at a meadow full of flowers, "
                    "touches the blossoms and lies down to rest – with a castle in the background. A quiet moment "
                    "after a long journey.",
                    "My process: first I created a character reference of the knight so that he looks the same in "
                    "every scene. I made the stills with Higgsfield and Claude and then animated them with Magnific "
                    "(Kling 3.0). I edited the film in Premiere Pro and designed the making-of in After Effects.",
                ],
                "services": ["Artificial intelligence", "AI video", "Video editing", "Motion design"],
                "captions": [
                    "The finished short film. Every scene was created with AI: images with Higgsfield, animation "
                    "with Magnific (Kling 3.0), editing in Premiere Pro.",
                    "First I created a character reference – from the front, the side and the back – so the knight "
                    "looks the same in every scene.",
                    "Two keyframes from Higgsfield. I then turned these stills into the animated scenes.",
                    "Making-of: from the stills (Higgsfield and Claude) to the animated scenes (Magnific, Kling 3.0), "
                    "designed in After Effects.",
                ],
            },
            "issca": {
                "category": "Motion graphics & video",
                "title": "Motion graphics for the ISSCA Regenerative Medicine Summit",
                "heading": "Motion graphics for the ISSCA Regenerative Medicine Summit",
                "text": [
                    "I created the motion graphics and video content for the ISSCA Regenerative Medicine Global "
                    "Summit 2025 and the ISSCA 119 conference in Lisbon, including live event animations for the LED "
                    "stage screens and a full recap video with speaker highlights and the key moments of the event.",
                    "Alongside the main event productions, I created a series of branded intro stingers for ISSCA’s "
                    "online course programs (Biohacking, Muse Cell and Peptidos) as well as a series of AI-animated "
                    "speaker portraits used to promote the summit lineup on social media.",
                    "On top of that came vertical social media reels and explainer videos for patients.",
                ],
                "services": ["Motion graphics", "Video editing", "Event branding", "AI-assisted animation"],
                "link": "View on Behance",
                "captions": [
                    "Speaker presentation for the ISSCA 119 conference in Lisbon: opener, introduction of the "
                    "speakers and impressions from the stage.",
                    "Recap video of the ISSCA speaker dinner in Peru – from welcoming the guests to dinner and the "
                    "final toast.",
                    "Logo animation for the main LED stage wall in an ultra-wide format.",
                    "Live footage from the ISSCA Global Summit with the branded opening titles and motion graphics "
                    "on the LED stage screens.",
                    "A selection of vertical social media reels – on topics such as stem cells, heart tissue and "
                    "physician certification, designed with kinetic typography.",
                    "The series of AI-animated speaker portraits used to promote the summit lineup on social media – "
                    "the compilation on the left, a single portrait on the right.",
                    "Overview of the intro stingers for the online courses Biohacking, Advanced Peptide and Advanced "
                    "Muse Cell – each in landscape and portrait format.",
                    "Branded intro stinger for ISSCA’s online Biohacking course program.",
                    "Branded intro stinger for ISSCA’s online Peptidos course program.",
                    "Explainer video for patients on the step-by-step dosing of semaglutide, with animated text overlays.",
                ],
            },
            "sora-matcha-co": {
                "category": "AI branding & image generation",
                "title": "SORA Matcha Co. — AI brand world",
                "heading": "SORA Matcha Co.<br>— AI brand world",
                "text": [
                    "An AI-generated brand world for the fictional matcha brand SORA with three flavors: Matcha "
                    "Clásico, Matcha Yuzu and Matcha Coco.",
                    "My process: with Higgsfield I created studio-style product shots and outdoor scenes, plus "
                    "illustrated characters that play with the cups as brand mascots. I composed the images in "
                    "Photoshop and then animated them with AI. Finally, I finished the 15-second spot with German "
                    "copy in After Effects.",
                ],
                "services": ["Artificial intelligence", "Branding", "Image generation", "Motion design"],
                "captions": [
                    "Commercial for three new flavors (15 seconds). The scenes are animated with AI; I did the copy "
                    "and editing in After Effects.",
                    "The three flavors of the fictional brand SORA: Matcha Clásico, Matcha Yuzu and Matcha Coco – "
                    "created with AI and composed in Photoshop.",
                    "Studio-style product shots, created entirely with AI (Higgsfield).",
                    "Illustrated characters as brand mascots, combined with realistic product scenes. These images "
                    "were the basis for the animations in the spot.",
                ],
            },
            "venezuela-recap": {
                "category": "AI comedy & memes",
                "title": "Venezuela Recap — AI memes",
                "heading": "Venezuela Recap<br>— AI memes",
                "text": [
                    "A series of short, humorous AI videos about Venezuelan meme culture – typical scenes from "
                    "Venezuela, retold with AI.",
                    "My process: first I created references, for example a character study for the horse and the "
                    "empty shop as a location. Then I generated the scenes with Higgsfield and adjusted details, "
                    "such as the bottle in one scene. I animated short clips from the images, then edited them and "
                    "added sound in Adobe Premiere Pro.",
                ],
                "services": ["Artificial intelligence", "AI video", "Comedy", "Video editing"],
                "captions": [
                    "A short recap of several scenes from the series, edited in Premiere Pro.",
                    "A scene from the series: a white horse in a supermarket, animated from an AI image.",
                    "Preparation: a character study for the horse and the empty shop as a location, which I then "
                    "combined into one scene.",
                    "More scenes from the series: a motorbike show in the barrio and a taxi ride.",
                    "Before and after: I created the bottle separately and placed it in the image instead of the glass.",
                ],
            },
            "novita-muebles": {
                "category": "Outdoor advertising & POP material for Novita Muebles",
                "title": "Outdoor advertising & POP material for Novita Muebles",
                "heading": "Outdoor advertising &amp;<br>POP material for<br>Novita Muebles",
                "text": [
                    "Outdoor advertising and roll-up displays for Novita Muebles, a furniture chain with stores in "
                    "Valencia, Caracas, Barquisimeto and Maracaibo (Venezuela). The campaign promoted the brands "
                    "Artie and Trimmel in public spaces and at the point of sale – from large billboards on busy "
                    "roads to roll-up banners in the showroom.",
                ],
                "services": ["Outdoor advertising", "POP material"],
                "captions": [
                    "Roll-up banners in the showroom for the brands Artie and Trimmel.",
                    "Billboard on a main road, “Higold” range.",
                    "Street scene in Caracas with a billboard in the background.",
                    "Construction fence banner in Naguanagua, Valencia – the most eye-catching design of the campaign.",
                ],
            },
        },
    },

    "es": {
        "site": {
            "title": "Ernesto Carrera | Diseñador gráfico, motion designer y editor de video",
            "description": "Portfolio de Ernesto Carrera, diseñador gráfico, motion designer y editor de video: "
                           "publicidad exterior, identidad de marca, motion design y proyectos con IA.",
            "available": "Disponible a partir de febrero de 2027",
        },
        "hero": {
            "title": "Diseño gráfico<br>que convence.",
            "text": "Diseño estratégico para impresos, digital y video, desde la idea hasta la ejecución.",
            "cta": "Contactar",
        },
        "services": ["Publicidad exterior y POP", "Identidad de marca", "Diseño editorial y flyers",
                     "Diseño para redes sociales", "Motion design / video", "Diseño de empaques (3D)",
                     "Consultoría creativa"],
        "about": [
            "Me encanta convertir ideas en algo tangible a través del diseño. Lo que empezó como un hobby se "
            "convirtió en mi vocación cuando descubrí que el diseño no solo puede verse bien, sino también "
            "funcionar mejor.",
            "Me enfoco en identidad de marca, publicidad exterior y motion design, desde el primer boceto hasta la "
            "producción final. Ya sea un afiche, un roll-up o un video corto: mi objetivo es que el diseño no solo "
            "se vea bien, sino que también conecte con el público.",
            "Con los pequeños detalles soy un poco perfeccionista, porque para mí eso es lo que hace bueno a un "
            "diseño. Esa atención al detalle me ayuda a crear relaciones sólidas con mis clientes: saben que trato "
            "su proyecto con el mismo cuidado que el mío.",
        ],
        "footer": {"before": "Vamos a", "words": ["crear", "diseñar", "construir"], "after": "algo grande juntos."},
        "groups": {
            "projekte": ("Proyectos", "destacados"),
            "branding": ("Branding", "Marcas con carácter."),
            "social-media": ("Redes sociales", "Posts que conectan."),
            "ki": ("Proyectos con IA", "Experimentos con IA."),
        },
        "projects": {
            "hermanos-morales": {
                "category": "Identidad de marca",
                "title": "Hermanos Morales 88 — Identidad de marca",
                "heading": "Hermanos Morales 88<br>— Identidad de marca",
                "text": [
                    "Identidad visual para Hermanos Morales 88, un negocio familiar de embutidos y charcutería. El "
                    "logo combina las iniciales HM con una lonja de queso: fácil de reconocer y con un guiño de humor.",
                    "Desde el primer boceto hasta las aplicaciones: etiquetas para los empaques, bolso de delivery, "
                    "delantal, valla publicitaria y tarjetas de presentación. La paleta cálida de rojo, naranja y "
                    "amarillo despierta el apetito, y la tipografía (Gilroy y Fritch) le da una imagen fuerte y cercana.",
                ],
                "services": ["Diseño de logo", "Identidad de marca", "Empaques", "Publicidad exterior"],
                "link": "Ver en Behance",
                "captions": ["La presentación completa de la marca: bocetos, variantes del logo, paleta de colores, "
                             "tipografía y aplicaciones."],
            },
            "maximus-detailing": {
                "category": "Identidad de marca",
                "title": "Maximus Detailing — Identidad de marca",
                "heading": "Maximus Detailing<br>— Identidad de marca",
                "text": [
                    "Identidad de marca para Maximus Detailing, un servicio profesional de detailing automotriz. El "
                    "centro es un monograma con la M y la A que recuerda a los escudos clásicos y transmite calidad.",
                    "El sistema incluye logotipo, monograma y emblema, y se aplicó en la rotulación del vehículo, "
                    "camisetas del equipo, gorras y tarjetas de presentación. Verde menta combinado con negro y gris, "
                    "más Gilroy y Source Serif para un contraste entre lo moderno y lo elegante.",
                ],
                "services": ["Diseño de logo", "Identidad de marca", "Rotulación de vehículos", "Merchandising"],
                "link": "Ver en Behance",
                "captions": ["La presentación completa de la marca: sistema de logo, rotulación del vehículo, ropa, "
                             "tipografía, colores y tarjetas de presentación."],
            },
            "braunis": {
                "category": "Identidad de marca y empaque",
                "title": "Braunis — Identidad de marca",
                "heading": "Braunis<br>— Identidad de marca",
                "text": [
                    "Una identidad de marca divertida para Braunis, una pequeña marca de brownies. El corazón es una "
                    "carita sonriente que aparece con distintas expresiones y le da personalidad a la marca.",
                    "A partir del personaje nacen un patrón, stickers, cajas para brownies y bolsas de papel. La "
                    "paleta de morado, lila, arena y menta se aleja a propósito del marrón típico, y Gilroy junto a "
                    "una tipografía display redondeada refuerzan el tono amigable.",
                ],
                "services": ["Diseño de logo", "Identidad de marca", "Diseño de empaques", "Ilustración"],
                "link": "Ver en Behance",
                "captions": ["La presentación completa de la marca: logo, patrón, empaques, stickers, paleta de "
                             "colores y tipografía."],
            },
            "pb-travel": {
                "category": "Identidad de marca",
                "title": "PB Travel — Identidad de marca",
                "heading": "PB Travel<br>— Identidad de marca",
                "text": [
                    "Logo e identidad visual para la agencia de viajes PB Travel. El encargo: rojo y blanco, moderno "
                    "y fácil de aplicar.",
                    "De los primeros bocetos nació un logotipo compacto en el que la p y la b se fusionan en un solo "
                    "signo. Incluye versiones en positivo y negativo, un símbolo reducido, paleta de colores, "
                    "tipografía (Gilroy y Montserrat) y aplicaciones como letrero luminoso, sitio web y tarjetas de "
                    "presentación.",
                ],
                "services": ["Diseño de logo", "Identidad de marca", "Presentación"],
                "captions": ["La presentación completa de la marca: bocetos, variantes del logo, paleta de colores, "
                             "tipografía y aplicaciones."],
            },
            "oktan": {
                "category": "Comercial con IA (spec ad)",
                "title": "OKTAN Energy Drink — Comercial con IA",
                "heading": "OKTAN Energy Drink<br>— Comercial con IA",
                "client": "Proyecto personal (spec ad)",
                "text": [
                    "Un comercial ficticio para la bebida energética OKTAN, lo que se conoce como spec ad, hecho "
                    "completamente con IA. La historia transcurre en una competencia de fitness dentro de una arena: "
                    "la salida, las estaciones, las gradas llenas y, al final, la lata como recompensa, con los cuatro "
                    "sabores lima, arándano, cereza y cassis.",
                    "Así lo hice: con Claude Code construí en Blender un blockout 3D con la arena, los movimientos de "
                    "cámara y el timing de cada escena. Ese blockout fue la base para la IA: con Higgsfield (Seedance "
                    "2.5) generé a partir de él las imágenes realistas. La edición y el sonido los hice en Premiere Pro.",
                ],
                "services": ["Inteligencia artificial", "Video con IA", "Blockout 3D (Blender)", "Edición de video"],
                "captions": [
                    "El spot terminado en formato horizontal: desde la salida en la arena hasta la presentación de los "
                    "cuatro sabores.",
                    "Versión vertical para redes sociales: arriba el blockout de Blender, abajo el resultado con IA "
                    "(Seedance 2.5), para mostrar el camino del boceto 3D a la imagen final.",
                ],
            },
            "ki-experimente": {
                "name": "Experimentos con IA",
                "category": "Higgsfield y video con IA",
                "title": "Experimentos con IA — Higgsfield y video con IA",
                "heading": "Experimentos con IA<br>— Higgsfield y video",
                "client": "Proyecto personal",
                "text": [
                    "Experimentos cortos en los que pruebo nuevas herramientas de IA y pongo a prueba sus límites: "
                    "desde reemplazar a una persona en un video real hasta transiciones entre el mundo digital y el real.",
                    "Ambos clips se hicieron con Higgsfield: uno con Genjutsu a partir de un video real y otro como "
                    "un vuelo de cámara FPV que pasa de un paisaje digital luminoso a una escena real junto a un "
                    "lago de montaña.",
                ],
                "services": ["Inteligencia artificial", "Video con IA", "Higgsfield Genjutsu"],
                "captions": [
                    "Antes y después: a la izquierda el video original, a la derecha la versión con IA hecha con "
                    "Higgsfield Genjutsu. Se reemplazó a la persona y se mantienen el movimiento de cámara, la luz "
                    "y la perspectiva.",
                    "Vuelo de cámara FPV en vertical: un paisaje digital de neón se transforma en pleno vuelo en una "
                    "escena real junto a un lago de montaña.",
                ],
            },
            "repuestos-guaicaipuro": {
                "category": "Diseño para redes sociales",
                "title": "Repuestos Guaicaipuro — Diseño para redes sociales",
                "heading": "Repuestos Guaicaipuro<br>— Redes sociales",
                "text": [
                    "Posts para redes sociales de Repuestos Guaicaipuro, una tienda de repuestos para carros en "
                    "Venezuela. El objetivo era hacer cercano e interesante un rubro bastante técnico.",
                    "Además de posts de producto claros, desarrollé formatos interactivos (adivinanzas, trivias y "
                    "encuestas que invitan a comentar) y posts emocionales en torno al Día del Padre.",
                ],
                "services": ["Diseño para redes sociales", "Formatos de contenido", "Edición de imagen", "Campañas"],
                "captions": [
                    "Posts de producto: repuestos recortados y presentados con claridad, con modelo de vehículo y marca.",
                    "Formatos interactivos: adivinanzas, trivias y encuestas sobre carros que hacen participar a la "
                    "comunidad.",
                    "Posts emocionales en torno al Día del Padre: pequeños momentos entre padres e hijos alrededor "
                    "del carro.",
                ],
            },
            "suplementos-val": {
                "category": "Diseño para redes sociales",
                "title": "Suplementos VAL — Diseño para redes sociales",
                "heading": "Suplementos VAL<br>— Redes sociales",
                "text": [
                    "Posts para redes sociales de Suplementos VAL, una tienda de nutrición deportiva, para el "
                    "lanzamiento de la marca Applied Nutrition en su catálogo.",
                    "Para cada grupo de productos (proteínas, ganadores de peso, creatina, pre-entrenos, "
                    "multivitamínicos y precursores de testosterona) diseñé un post dentro del mismo sistema: un "
                    "mensaje claro arriba, productos con sus porciones y siempre en los colores de la marca.",
                ],
                "services": ["Diseño para redes sociales", "Comunicación de producto", "Sistema de layout"],
                "captions": [
                    "Post de anuncio: Applied Nutrition ya está disponible.",
                    "Serie de productos: un mismo layout para todas las categorías, para que el feed se vea coherente.",
                ],
            },
            "suplementos-fitness-vip": {
                "category": "Diseño para redes sociales",
                "title": "Suplementos Fitness VIP — Diseño para redes sociales",
                "heading": "Suplementos Fitness VIP<br>— Redes sociales",
                "text": [
                    "Posts para redes sociales de Suplementos Fitness VIP, una distribuidora de nutrición deportiva. "
                    "El estilo es intencionalmente llamativo y lleno de energía, pensado para el público del gimnasio.",
                    "Los posts acompañan el lanzamiento de una nueva marca, promocionan combos de productos e invitan "
                    "a interactuar con comparativas directas.",
                ],
                "services": ["Diseño para redes sociales", "Comunicación de producto", "Edición de imagen"],
                "captions": ["Lanzamiento de marca, oferta de combo, comparativa de productos y post de producto."],
            },
            "der-ritter": {
                "category": "Cortometraje con IA",
                "title": "Der Ritter — Cortometraje con IA",
                "heading": "Der Ritter<br>— Cortometraje con IA",
                "text": [
                    "Un cortometraje con IA sobre un caballero: con la luz dorada del atardecer llega a un prado "
                    "lleno de flores, las acaricia y se acuesta a descansar, con un castillo al fondo. Un momento de "
                    "calma después de un largo viaje.",
                    "Así lo hice: primero creé una referencia del personaje para que el caballero se viera igual en "
                    "todas las escenas. Las imágenes fijas las hice con Higgsfield y Claude y luego las animé con "
                    "Magnific (Kling 3.0). Edité la película en Premiere Pro y diseñé el making-of en After Effects.",
                ],
                "services": ["Inteligencia artificial", "Video con IA", "Edición de video", "Motion design"],
                "captions": [
                    "El cortometraje terminado. Todas las escenas se crearon con IA: imágenes con Higgsfield, "
                    "animación con Magnific (Kling 3.0) y edición en Premiere Pro.",
                    "Primero creé una referencia del personaje (de frente, de perfil y de espaldas) para que el "
                    "caballero se vea igual en todas las escenas.",
                    "Dos fotogramas clave de Higgsfield. A partir de estas imágenes fijas creé después las escenas "
                    "animadas.",
                    "Making-of: el camino de las imágenes fijas (Higgsfield y Claude) a las escenas animadas "
                    "(Magnific, Kling 3.0), diseñado en After Effects.",
                ],
            },
            "issca": {
                "category": "Motion graphics y video",
                "title": "Motion graphics para el ISSCA Regenerative Medicine Summit",
                "heading": "Motion graphics para el ISSCA Regenerative Medicine Summit",
                "text": [
                    "Creé los motion graphics y el contenido en video para el ISSCA Regenerative Medicine Global "
                    "Summit 2025 y la conferencia ISSCA 119 en Lisboa, incluidas animaciones en vivo para las "
                    "pantallas LED del escenario y un video recap completo con los mejores momentos de los ponentes "
                    "y del evento.",
                    "Además de las producciones principales del evento, creé una serie de intros con la marca para "
                    "los programas de cursos en línea de ISSCA (Biohacking, Muse Cell y Peptidos) y una serie de "
                    "retratos de ponentes animados con IA para promocionar el lineup del summit en redes sociales.",
                    "También hice reels verticales para redes sociales y videos explicativos para pacientes.",
                ],
                "services": ["Motion graphics", "Edición de video", "Branding de eventos", "Animación con apoyo de IA"],
                "link": "Ver en Behance",
                "captions": [
                    "Presentación de ponentes para la conferencia ISSCA 119 en Lisboa: opener, presentación de los "
                    "ponentes e imágenes del escenario.",
                    "Video recap de la cena de ponentes de ISSCA en Perú: desde la llegada de los invitados y la "
                    "cena hasta el brindis final.",
                    "Animación del logo para la pantalla LED principal del escenario, en formato ultra panorámico.",
                    "Imágenes en vivo del ISSCA Global Summit con los títulos de apertura y los motion graphics en "
                    "las pantallas LED del escenario.",
                    "Selección de reels verticales para redes sociales, sobre temas como células madre, tejido "
                    "cardíaco y la certificación de médicos, diseñados con tipografía cinética.",
                    "La serie de retratos de ponentes animados con IA para promocionar el lineup del summit en "
                    "redes: a la izquierda la recopilación, a la derecha un retrato individual.",
                    "Resumen de las intros de los cursos en línea Biohacking, Advanced Peptide y Advanced Muse Cell, "
                    "cada una en formato horizontal y vertical.",
                    "Intro con la marca para el programa de cursos en línea Biohacking de ISSCA.",
                    "Intro con la marca para el programa de cursos en línea Peptidos de ISSCA.",
                    "Video explicativo para pacientes sobre la dosificación progresiva de semaglutida, con textos "
                    "animados.",
                ],
            },
            "sora-matcha-co": {
                "category": "Branding con IA y generación de imágenes",
                "title": "SORA Matcha Co. — Universo de marca con IA",
                "heading": "SORA Matcha Co.<br>— Universo de marca con IA",
                "text": [
                    "Un universo de marca generado con IA para la marca ficticia de matcha SORA, con tres sabores: "
                    "Matcha Clásico, Matcha Yuzu y Matcha Coco.",
                    "Así lo hice: con Higgsfield creé fotos de producto estilo estudio y escenas al aire libre, "
                    "además de personajes ilustrados que juegan con los vasos como mascotas de la marca. Compuse las "
                    "imágenes en Photoshop y luego las animé con IA. Al final terminé el spot de 15 segundos con "
                    "textos en alemán en After Effects.",
                ],
                "services": ["Inteligencia artificial", "Branding", "Generación de imágenes", "Motion design"],
                "captions": [
                    "Spot para tres nuevos sabores (15 segundos). Las escenas están animadas con IA; los textos y la "
                    "edición los hice en After Effects.",
                    "Los tres sabores de la marca ficticia SORA: Matcha Clásico, Matcha Yuzu y Matcha Coco, creados "
                    "con IA y compuestos en Photoshop.",
                    "Fotos de producto estilo estudio, creadas completamente con IA (Higgsfield).",
                    "Personajes ilustrados como mascotas de la marca, combinados con escenas de producto realistas. "
                    "Estas imágenes fueron la base de las animaciones del spot.",
                ],
            },
            "venezuela-recap": {
                "category": "Comedia y memes con IA",
                "title": "Venezuela Recap — Memes con IA",
                "heading": "Venezuela Recap<br>— Memes con IA",
                "text": [
                    "Una serie de videos cortos y divertidos hechos con IA sobre la cultura de memes venezolana: "
                    "escenas típicas de Venezuela contadas de nuevo con IA.",
                    "Así lo hice: primero creé referencias, por ejemplo un estudio de personaje para el caballo y la "
                    "bodega vacía como locación. Luego generé las escenas con Higgsfield y ajusté detalles, como la "
                    "botella de una escena. A partir de las imágenes animé clips cortos y los edité y sonoricé en "
                    "Adobe Premiere Pro.",
                ],
                "services": ["Inteligencia artificial", "Video con IA", "Comedia", "Edición de video"],
                "captions": [
                    "Un recap corto con varias escenas de la serie, editado en Premiere Pro.",
                    "Una escena de la serie: un caballo blanco en un supermercado, animado a partir de una imagen "
                    "hecha con IA.",
                    "Preparación: un estudio de personaje para el caballo y la bodega vacía como locación. Después "
                    "combiné ambos en una escena.",
                    "Más escenas de la serie: un show de motos en el barrio y un viaje en taxi.",
                    "Antes y después: creé la botella por separado y la coloqué en la imagen en lugar del vaso.",
                ],
            },
            "novita-muebles": {
                "category": "Publicidad exterior y material POP para Novita Muebles",
                "title": "Publicidad exterior y material POP para Novita Muebles",
                "heading": "Publicidad exterior y<br>material POP para<br>Novita Muebles",
                "text": [
                    "Publicidad exterior y roll-ups para Novita Muebles, una cadena de muebles con tiendas en "
                    "Valencia, Caracas, Barquisimeto y Maracaibo (Venezuela). La campaña promocionó las marcas Artie "
                    "y Trimmel en la vía pública y en el punto de venta: desde vallas en avenidas muy transitadas "
                    "hasta roll-ups en el showroom.",
                ],
                "services": ["Publicidad exterior", "Material POP"],
                "captions": [
                    "Roll-ups en el showroom para las marcas Artie y Trimmel.",
                    "Valla publicitaria en una avenida principal, línea “Higold”.",
                    "Escena urbana en Caracas con una valla al fondo.",
                    "Banner en una cerca de obra en Naguanagua, Valencia: el diseño más llamativo de la campaña.",
                ],
            },
        },
    },
}
