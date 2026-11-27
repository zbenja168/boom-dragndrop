BRICK = {
    "brick_num": 34,
    "brick_title": "Inborn Errors of Amino Acid Metabolism",
    "games": [
        {
            "slug": "enzyme_deficiencies",
            "title": "Enzyme Deficiencies",
            "subtitle": "Match each inborn error to its deficient enzyme, the amino acid involved, and its hallmark feature",
            "categories": ["Deficient Enzyme", "Amino Acid Involved", "Hallmark Feature"],
            "data": {
                "Phenylketonuria (PKU)": {
                    "Deficient Enzyme": "Phenylalanine hydroxylase (PAH)",
                    "Amino Acid Involved": "Phenylalanine (cannot form tyrosine)",
                    "Hallmark Feature": "Hypopigmentation, musty odor, neurologic impairment"
                },
                "Albinism": {
                    "Deficient Enzyme": "Tyrosinase",
                    "Amino Acid Involved": "Tyrosine (melanin synthesis)",
                    "Hallmark Feature": "Pale skin, blond hair, blue eyes, melanoma risk"
                },
                "Alkaptonuria (AKU)": {
                    "Deficient Enzyme": "Homogentisate oxidase",
                    "Amino Acid Involved": "Tyrosine (catabolism block)",
                    "Hallmark Feature": "Dark urine, ochronosis, early-onset arthritis"
                },
                "Maple syrup urine disease (MSUD)": {
                    "Deficient Enzyme": "Branched-chain alpha-ketoacid dehydrogenase",
                    "Amino Acid Involved": "Valine, leucine, isoleucine (BCAAs)",
                    "Hallmark Feature": "Burnt-sugar urine, neurotoxicity, low muscle tone"
                },
                "Homocystinuria": {
                    "Deficient Enzyme": "Cystathionine beta-synthase (CBS)",
                    "Amino Acid Involved": "Homocysteine and methionine",
                    "Hallmark Feature": "Elevated homocysteine, tall build with long limbs"
                },
                "Methylmalonic acidemia": {
                    "Deficient Enzyme": "Methylmalonyl-CoA mutase",
                    "Amino Acid Involved": "Valine, isoleucine, methionine, threonine",
                    "Hallmark Feature": "High anion gap acidosis with elevated methylmalonic acid"
                }
            }
        },
        {
            "slug": "vitamin_rescue",
            "title": "Vitamin Supplementation Strategies",
            "subtitle": "Match each disorder to its vitamin-based therapy and the cofactor role that makes it work",
            "categories": ["Vitamin Therapy", "Cofactor Role"],
            "data": {
                "PKU (PAH variants)": {
                    "Vitamin Therapy": "Tetrahydrobiopterin / sapropterin (BH4)",
                    "Cofactor Role": "BH4 is the PAH cofactor; boosts residual activity in responsive cases"
                },
                "Homocystinuria (CBS deficiency)": {
                    "Vitamin Therapy": "Vitamin B6 (pyridoxine)",
                    "Cofactor Role": "PLP is the cofactor for cystathionine beta-synthase"
                },
                "Homocystinuria (methionine synthase deficiency)": {
                    "Vitamin Therapy": "Vitamin B12 (methylcobalamin)",
                    "Cofactor Role": "Methyl-B12 is the cofactor for methionine synthase"
                },
                "MSUD": {
                    "Vitamin Therapy": "Thiamine (as TPP)",
                    "Cofactor Role": "TPP is the cofactor for the alpha-ketoacid dehydrogenase complex"
                },
                "Methylmalonic acidemia": {
                    "Vitamin Therapy": "Adenosyl-cobalamin (vitamin B12)",
                    "Cofactor Role": "Adenosyl-B12 is the cofactor for methylmalonyl-CoA mutase"
                }
            }
        },
        {
            "slug": "odors_and_markers",
            "images": {"Cystinuria": "pic_img/bopic-031.jpg"},
            "title": "Diagnostic Odors and Markers",
            "subtitle": "Match each disorder to its characteristic smell and the accumulating intermediate that causes it",
            "categories": ["Characteristic Odor", "Accumulating Intermediate"],
            "data": {
                "PKU": {
                    "Characteristic Odor": "Musty or mousey, like an uncleaned rodent cage",
                    "Accumulating Intermediate": "Phenylacetate formed from excess phenylalanine"
                },
                "MSUD": {
                    "Characteristic Odor": "Maple syrup or burnt sugar",
                    "Accumulating Intermediate": "Branched-chain alpha-keto acids"
                },
                "Isovaleric acidemia": {
                    "Characteristic Odor": "Sweaty feet",
                    "Accumulating Intermediate": "Isovaleric acid derived from leucine catabolism"
                },
                "Cystinuria": {
                    "Characteristic Odor": "Rotten eggs (sulfur)",
                    "Accumulating Intermediate": "Cystine and other basic amino acids in the urine"
                }
            }
        },
        {
            "slug": "transport_and_organic_acidemias",
            "images": {"Cystinuria": "pic_img/bopic-031.jpg"},
            "title": "Transporter Defects and Organic Acidemias",
            "subtitle": "Match each disorder to its defective protein or enzyme and its distinguishing clinical marker",
            "categories": ["Defective Protein or Enzyme", "Distinguishing Marker"],
            "data": {
                "Cystinuria": {
                    "Defective Protein or Enzyme": "Basic amino acid transporter (SLC3A1 / SLC7A9)",
                    "Distinguishing Marker": "Hexagonal cystine kidney stones"
                },
                "Hartnup disease": {
                    "Defective Protein or Enzyme": "Neutral amino acid transporter (SLC6A19)",
                    "Distinguishing Marker": "Pellagra-like features from tryptophan loss"
                },
                "Propionic acidemia": {
                    "Defective Protein or Enzyme": "Propionyl-CoA carboxylase (biotin-dependent)",
                    "Distinguishing Marker": "Propionyl-CoA buildup with hyperammonemia and acidosis"
                },
                "Isovaleric acidemia": {
                    "Defective Protein or Enzyme": "Isovaleryl-CoA dehydrogenase (FAD-dependent)",
                    "Distinguishing Marker": "Isovaleryl-glycine and hydroxy-isovaleric acid"
                },
                "Malignant PKU": {
                    "Defective Protein or Enzyme": "Dihydropteridine reductase",
                    "Distinguishing Marker": "Failed BH4 recycling, low dopamine and serotonin"
                }
            }
        }
    ]
}
