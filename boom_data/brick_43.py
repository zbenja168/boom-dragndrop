BRICK = {
    "brick_num": 43,
    "brick_title": "Numerical and Structural Chromosomal Alterations (2/3) - Subchromosomal Deletion Syndromes",
    "games": [
        {
            "slug": "karyotype_to_syndrome",
            "title": "Karyotype to Syndrome",
            "subtitle": "Match each syndrome to its karyotype notation and the chromosomal change it represents",
            "categories": ["Syndrome", "Karyotype", "Chromosomal change"],
            "data": {
                "Cri du chat syndrome": {
                    "Syndrome": "high-pitched cat-like cry, microcephaly, intellectual disability",
                    "Karyotype": "46,XX,del(5p)",
                    "Chromosomal change": "deletion of the short arm of chromosome 5"
                },
                "22q11.2 deletion syndrome": {
                    "Syndrome": "DiGeorge / velocardiofacial syndrome",
                    "Karyotype": "46,XX,del(22q11.2)",
                    "Chromosomal change": "~3 Mb microdeletion on one copy of chromosome 22"
                },
                "Williams syndrome": {
                    "Syndrome": "elfin facies, overfriendliness, supravalvular aortic stenosis",
                    "Karyotype": "46,XX,del(7q11.23)",
                    "Chromosomal change": "microdeletion on the long arm of chromosome 7"
                },
                "Klinefelter syndrome": {
                    "Syndrome": "male with an extra X chromosome",
                    "Karyotype": "47,XXY",
                    "Chromosomal change": "numerical gain of a whole sex chromosome"
                },
                "Turner syndrome": {
                    "Syndrome": "female missing an X chromosome",
                    "Karyotype": "45,X",
                    "Chromosomal change": "numerical loss of a whole sex chromosome"
                }
            }
        },
        {
            "slug": "structural_variant_types",
            "title": "Types of Subchromosomal Structural Variants",
            "subtitle": "Match each structural variant to what happens to the segment and its effect on genetic material",
            "categories": ["Change to the segment", "Chromosomes involved", "Effect on genetic material"],
            "data": {
                "Deletion": {
                    "Change to the segment": "a segment is removed and lost",
                    "Chromosomes involved": "one chromosome",
                    "Effect on genetic material": "loss / decreased gene dosage"
                },
                "Duplication": {
                    "Change to the segment": "a segment is copied and repeated",
                    "Chromosomes involved": "one chromosome",
                    "Effect on genetic material": "gain / increased gene dosage"
                },
                "Insertion": {
                    "Change to the segment": "a segment is added at a new position",
                    "Chromosomes involved": "one chromosome",
                    "Effect on genetic material": "extra material relocated to a new site"
                },
                "Inversion": {
                    "Change to the segment": "a segment is flipped to reverse orientation",
                    "Chromosomes involved": "one chromosome",
                    "Effect on genetic material": "usually no net gain or loss"
                },
                "Translocation": {
                    "Change to the segment": "a segment is moved to a different chromosome",
                    "Chromosomes involved": "two chromosomes",
                    "Effect on genetic material": "balanced = no net change, but can disrupt genes"
                }
            }
        },
        {
            "slug": "deletion_syndrome_profiles",
            "images": {"Fanconi anemia": "pic_img/blpic-075.jpg"},
            "title": "Deletion Syndrome Clinical Profiles",
            "subtitle": "Match each condition to its genetic mechanism, chromosome region, and board buzzword",
            "categories": ["Genetic mechanism / cause", "Chromosome or region", "Board buzzword"],
            "data": {
                "22q11.2 deletion syndrome": {
                    "Genetic mechanism / cause": "recurrent deletion via nonallelic homologous recombination",
                    "Chromosome or region": "chromosome 22 (22q11.2)",
                    "Board buzzword": "conotruncal cardiac defect, hypocalcemia, thymic aplasia (CATCH-22)"
                },
                "Williams syndrome": {
                    "Genetic mechanism / cause": "recurrent deletion via nonallelic homologous recombination",
                    "Chromosome or region": "chromosome 7 (7q11.23)",
                    "Board buzzword": "supravalvular aortic stenosis, hypercalcemia, overfriendliness"
                },
                "Cri du chat syndrome": {
                    "Genetic mechanism / cause": "nonrecurrent deletion via nonhomologous end joining",
                    "Chromosome or region": "chromosome 5 (5p terminal)",
                    "Board buzzword": "high-pitched cat-like cry, microcephaly"
                },
                "Fanconi anemia": {
                    "Genetic mechanism / cause": "defective nonhomologous end joining (NHEJ) DNA repair",
                    "Chromosome or region": "DNA-repair genes",
                    "Board buzzword": "frequent infections and malformed thumbs"
                },
                "Leukemia": {
                    "Genetic mechanism / cause": "chromosomal translocation fusing two chromosomes",
                    "Chromosome or region": "two rearranged chromosomes",
                    "Board buzzword": "easy bruising, low-grade fever, weight loss"
                }
            }
        }
    ]
}
