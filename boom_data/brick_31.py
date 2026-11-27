BRICK = {
    "brick_num": 31,
    "brick_title": "Basic Nutritional Requirements for Metabolism: Select Minerals",
    "games": [
        {
            "slug": "select_minerals_overview",
            "title": "Select Minerals at a Glance",
            "subtitle": "Match each mineral to its class, major role, and hallmark of deficiency",
            "categories": ["Mineral Class", "Major Physiologic Role", "Hallmark of Deficiency"],
            "data": {
                "Calcium": {
                    "Mineral Class": "Macromineral (major mineral)",
                    "Major Physiologic Role": "Bone hydroxyapatite, muscle contraction, clotting, cell signaling",
                    "Hallmark of Deficiency": "Tetany, paresthesias, and osteoporosis over time"
                },
                "Phosphorus": {
                    "Mineral Class": "Macromineral (major mineral)",
                    "Major Physiologic Role": "Component of ATP, DNA/RNA, and bone (~86% stored in bone)",
                    "Hallmark of Deficiency": "Muscle weakness; excess in renal failure causes renal osteodystrophy"
                },
                "Magnesium": {
                    "Mineral Class": "Macromineral (major mineral)",
                    "Major Physiologic Role": "Stabilizes ATP, maintains potassium balance, enables PTH secretion",
                    "Hallmark of Deficiency": "Tetany, fatigue/weakness, and cardiac arrhythmias"
                },
                "Zinc": {
                    "Mineral Class": "Trace mineral (micromineral)",
                    "Major Physiologic Role": "Cofactor for >100 enzymes including superoxide dismutase",
                    "Hallmark of Deficiency": "Acrodermatitis enteropathica; hypogonadism in children"
                },
                "Copper": {
                    "Mineral Class": "Trace mineral (micromineral)",
                    "Major Physiologic Role": "Cofactor for lysyl oxidase and others; needed for iron absorption",
                    "Hallmark of Deficiency": "Anemia with neurologic changes such as ataxia"
                }
            }
        },
        {
            "slug": "copper_dependent_enzymes",
            "title": "Copper-Dependent Enzymes",
            "subtitle": "Match each cuproenzyme to the reaction it drives and the system it supports",
            "categories": ["Action Catalyzed", "Product / Result", "System Supported"],
            "data": {
                "Lysyl oxidase": {
                    "Action Catalyzed": "Covalently cross-links lysine residues",
                    "Product / Result": "Strong, mature collagen fibrils",
                    "System Supported": "Connective tissue and blood vessels"
                },
                "Cytochrome c oxidase": {
                    "Action Catalyzed": "Transfers electrons from cytochrome c to oxygen",
                    "Product / Result": "Drives ATP generation at end of the ETC",
                    "System Supported": "Cellular energy production"
                },
                "Tyrosinase": {
                    "Action Catalyzed": "Oxidizes tyrosine",
                    "Product / Result": "Melanin pigment",
                    "System Supported": "Skin and hair pigmentation"
                },
                "Dopamine beta-hydroxylase": {
                    "Action Catalyzed": "Converts dopamine",
                    "Product / Result": "Norepinephrine",
                    "System Supported": "Catecholamine/nervous system signaling"
                },
                "Superoxide dismutase": {
                    "Action Catalyzed": "Converts the superoxide radical",
                    "Product / Result": "Hydrogen peroxide (less-damaging species)",
                    "System Supported": "Antioxidant defense against reactive oxygen species"
                }
            }
        },
        {
            "slug": "calcium_regulation",
            "title": "What Moves Free Calcium",
            "subtitle": "Match each factor to its effect on ionized calcium, the mechanism, and a typical setting",
            "categories": ["Effect on Free (Ionized) Ca2+", "Underlying Mechanism", "Typical Clinical Setting"],
            "data": {
                "Acidemia": {
                    "Effect on Free (Ionized) Ca2+": "Increases free ionized calcium",
                    "Underlying Mechanism": "Excess H+ displaces Ca2+ from albumin binding sites",
                    "Typical Clinical Setting": "High anion-gap metabolic acidosis"
                },
                "Alkalemia": {
                    "Effect on Free (Ionized) Ca2+": "Decreases free ionized calcium",
                    "Underlying Mechanism": "Fewer H+ leaves albumin sites free to bind Ca2+",
                    "Typical Clinical Setting": "Hyperventilation or vomiting"
                },
                "Hypoalbuminemia": {
                    "Effect on Free (Ionized) Ca2+": "Raises free fraction while total calcium falls",
                    "Underlying Mechanism": "Less albumin available to bind calcium",
                    "Typical Clinical Setting": "Nephrotic syndrome or cirrhosis"
                },
                "Hypomagnesemia": {
                    "Effect on Free (Ionized) Ca2+": "Lowers serum calcium",
                    "Underlying Mechanism": "Magnesium is required for PTH secretion",
                    "Typical Clinical Setting": "Chronic alcoholism or diuretic use"
                },
                "Excess PTH": {
                    "Effect on Free (Ionized) Ca2+": "Increases serum calcium",
                    "Underlying Mechanism": "Bone resorption, renal reabsorption, and calcitriol activation",
                    "Typical Clinical Setting": "Primary hyperparathyroidism"
                },
                "Calcitonin excess": {
                    "Effect on Free (Ionized) Ca2+": "Decreases serum calcium",
                    "Underlying Mechanism": "Inhibits osteoclasts and renal calcium reabsorption",
                    "Typical Clinical Setting": "Medullary thyroid carcinoma"
                }
            }
        },
        {
            "slug": "trace_mineral_disorders",
            "images": {"Acrodermatitis enteropathica": "pic_img/msk-46-037.jpg"},
            "title": "Trace-Mineral Disorders",
            "subtitle": "Match each disorder to its molecular defect, mineral status, and classic features",
            "categories": ["Molecular Defect", "Mineral Status", "Classic Features"],
            "data": {
                "Wilson disease": {
                    "Molecular Defect": "ATP7B mutation (defective hepatocyte copper-ATPase)",
                    "Mineral Status": "High body, free serum, and urine copper; low ceruloplasmin",
                    "Classic Features": "Kayser-Fleischer rings, cirrhosis, neuropsychiatric changes"
                },
                "Menkes disease": {
                    "Molecular Defect": "ATP7A mutation (copper trapped in enterocytes)",
                    "Mineral Status": "Low body, serum, and urine copper; low ceruloplasmin",
                    "Classic Features": "Brittle 'kinky' hair, seizures, failure to thrive"
                },
                "Acrodermatitis enteropathica": {
                    "Molecular Defect": "SLC39A4 defect in the ZIP4 zinc transporter",
                    "Mineral Status": "Severe zinc deficiency from poor intestinal absorption",
                    "Classic Features": "Perioral/acral dermatitis, diarrhea, and alopecia"
                },
                "Acquired copper deficiency": {
                    "Molecular Defect": "Malabsorption after gastric bypass or excess zinc intake",
                    "Mineral Status": "Low serum copper and low ceruloplasmin",
                    "Classic Features": "Anemia, ataxia/myelopathy, and vision changes"
                }
            }
        }
    ]
}
