BRICK = {
    "brick_num": 30,
    "brick_title": "Fat-Soluble Vitamins (A, D, E, K)",
    "games": [
        {
            "slug": "four_fat_soluble_vitamins",
            "title": "The Four Fat-Soluble Vitamins",
            "subtitle": "Match each fat-soluble vitamin to its main function, deficiency sign, and toxicity",
            "categories": ["Main Function", "Sign of Deficiency", "Notable Toxicity"],
            "data": {
                "Vitamin A (retinol)": {
                    "Main Function": "vision and regulation of gene expression / cell differentiation",
                    "Sign of Deficiency": "night blindness progressing to xerophthalmia and blindness",
                    "Notable Toxicity": "teratogenic birth defects; headache from intracranial hypertension"
                },
                "Vitamin D (calciferol)": {
                    "Main Function": "calcium and phosphate homeostasis for bone health",
                    "Sign of Deficiency": "rickets in children and osteomalacia in adults",
                    "Notable Toxicity": "hypercalcemia with kidney stones and vessel calcification"
                },
                "Vitamin E (tocopherol)": {
                    "Main Function": "antioxidant that protects lipid membranes and PUFAs",
                    "Sign of Deficiency": "hemolytic anemia in newborns and fat malabsorption",
                    "Notable Toxicity": "least toxic; high doses potentiate bleeding via vitamin K"
                },
                "Vitamin K": {
                    "Main Function": "coenzyme for carboxylation of clotting factors (hemostasis)",
                    "Sign of Deficiency": "prolonged coagulation time and bleeding",
                    "Notable Toxicity": "no tolerable upper limit established; very low toxicity"
                }
            }
        },
        {
            "slug": "vitamin_a_forms",
            "title": "Forms of Vitamin A and Retinoid Therapeutics",
            "subtitle": "Match each retinoid to its nature, function, and key clinical fact",
            "categories": ["Nature", "Function", "Key Fact"],
            "data": {
                "Retinol": {
                    "Nature": "the major transport and storage form of vitamin A",
                    "Function": "interconverted to the other active retinoids",
                    "Key Fact": "balanced by oxidoreductases such as ADH, ALDH, and RDH"
                },
                "Retinal (retinaldehyde)": {
                    "Nature": "the aldehyde form of vitamin A",
                    "Function": "component of rhodopsin, the light-sensing pigment of the retina",
                    "Key Fact": "isomerizes with light to trigger a G-protein cascade for vision"
                },
                "Retinoic acid (RA)": {
                    "Nature": "the hormonally active acid form of vitamin A",
                    "Function": "activates nuclear receptors to govern gene expression",
                    "Key Fact": "limits keratin production; used to treat psoriasis"
                },
                "Isotretinoin (Accutane)": {
                    "Nature": "13-cis-retinoic acid",
                    "Function": "treats cystic acne by promoting skin turnover and less oil",
                    "Key Fact": "teratogen requiring contraception and negative pregnancy tests"
                },
                "ATRA": {
                    "Nature": "all-trans-retinoic acid",
                    "Function": "first-line therapy for acute promyelocytic leukemia (APL)",
                    "Key Fact": "drives leukemic cells to differentiate; ~90% remission"
                }
            }
        },
        {
            "slug": "vitamin_d_activation",
            "title": "Vitamin D Activation Pathway",
            "subtitle": "Match each molecule or enzyme to its identity, site, and role",
            "categories": ["Identity", "Site", "Key Role"],
            "data": {
                "7-dehydrocholesterol": {
                    "Identity": "a D3 precursor derived from cholesterol",
                    "Site": "skin, where UVB energy acts on it",
                    "Key Role": "converted to D3, supplying ~90% of needs with adequate sun"
                },
                "25-hydroxylase": {
                    "Identity": "the first hydroxylating enzyme",
                    "Site": "liver",
                    "Key Role": "adds OH to carbon 25; not hormonally governed"
                },
                "25-OH D3 (calcidiol)": {
                    "Identity": "the first hydroxylated, inert metabolite",
                    "Site": "produced in and stored via the liver",
                    "Key Role": "long half-life; best serum marker of vitamin D status"
                },
                "1-alpha-hydroxylase": {
                    "Identity": "the second hydroxylating enzyme",
                    "Site": "kidney (also granuloma macrophages in sarcoidosis)",
                    "Key Role": "stimulated by PTH to produce the active hormone"
                },
                "1,25-OH D3 (calcitriol)": {
                    "Identity": "the biologically active steroid hormone form",
                    "Site": "generated in the kidney",
                    "Key Role": "activates nuclear receptors to raise serum calcium"
                }
            }
        },
        {
            "slug": "deficiency_toxicity_states",
            "images": {"Rickets": "pic_img/bopic-060.jpg"},
            "title": "Deficiency and Toxicity States",
            "subtitle": "Match each clinical state to its vitamin, deficiency/excess, and hallmark finding",
            "categories": ["Vitamin Involved", "Deficiency or Excess", "Hallmark Finding"],
            "data": {
                "Xerophthalmia": {
                    "Vitamin Involved": "vitamin A",
                    "Deficiency or Excess": "deficiency",
                    "Hallmark Finding": "night blindness, corneal xerosis, and Bitot's spots"
                },
                "Retinoid teratogenicity": {
                    "Vitamin Involved": "vitamin A",
                    "Deficiency or Excess": "excess (toxicity)",
                    "Hallmark Finding": "birth defects; why isotretinoin needs contraception"
                },
                "Rickets": {
                    "Vitamin Involved": "vitamin D",
                    "Deficiency or Excess": "deficiency",
                    "Hallmark Finding": "soft, bowed bones and delayed fontanelle closure in children"
                },
                "Nephrolithiasis and vascular calcification": {
                    "Vitamin Involved": "vitamin D",
                    "Deficiency or Excess": "excess (toxicity)",
                    "Hallmark Finding": "hypercalcemia, calcium oxalate stones, arteriosclerosis"
                },
                "Hemolytic anemia": {
                    "Vitamin Involved": "vitamin E",
                    "Deficiency or Excess": "deficiency",
                    "Hallmark Finding": "RBC lipid peroxidation in premature infants"
                },
                "Vitamin K deficiency bleeding (VKDB)": {
                    "Vitamin Involved": "vitamin K",
                    "Deficiency or Excess": "deficiency",
                    "Hallmark Finding": "newborn hemorrhage prevented by a vitamin K shot at birth"
                }
            }
        }
    ]
}
