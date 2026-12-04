# Critically reading scientific papers

1. Summarize briefly what the authors claim. See also point 3.

*Read the title and abstract. Summarize the claims in your own words or paste in the key sentences as a citation if they are very clear to you, for reference.*

The main idea of the paper is that leaf chemical composition provides information about plant form and function beyond conventional plant functional traits. The argue that metabolite chemistry can be summarised into a small number of measuravke metabolic traits and compared across plant species.
The study analysed leaf metabolomics data from 457 tropical and 339 temperate plant species. The authors examined 21 chemical descriptors for 4,292 identified metabolites, grouped correlated descriptors into five categories, and selected five representative properties: carbon hybridisation, hydrogen-bond acceptor count, molecular weight, XlogP and aromatic atom count. They then calculated average values for each species to create plant-level metabolic functional traits.
PCA revealed two main axes of variation, interpreted as chemical defence and leaf longevity. Together, they explained about 92% of the variation in the five metabolic traits. The authors also found that metabolic traits were largely independent of conventional plant functional traits. They concluded that metabolomic information provides additional dimensions for understanding plant form and function.

2. What are the authors’ hypotheses (or questions), tests (or ways they attempt to answer the questions), and conclusions? Are these supported? See also point 3.

*Read the last paragraph of the introduction; methods & results; first & last paragraphs of the discussion.*

The authors ask whether plant metabolic traits are related to conventional plant functional traits or reveal additional dimensions of plant variation. They consider whether metabolic traits support the existing framework or provide complementary information.
To investigate this, they analysed two existing tropical and temperate leaf-metabolome datasets generated using LC-MS. They calculated 21 chemical descriptors using the R package rcdk, selected five representative descriptors based on their correlations, and used PCA to examine variation among plant species. They then compared the metabolic traits with eight conventional plant functional traits.
The results support the conclusion that metabolic traits provide information largely independent of conventional functional traits. However, the interpretations of the two main axes as chemical defence and leaf longevity should be treated cautiously, as these functions were not directly measured. Differences between the two datasets and incomplete metabolite annotations are also limitations.
Overall, the statistical conclusions are supported, but the functional interpretations should be considered plausible explanations rather than definitive proof.
For the figures:
Figure 1: Shows correlations among 21 chemical descriptors and explains the selection of five representative descriptors.
Figure 2: Shows chemical variation among metabolite families, highlighting both their characteristic properties and their overlap.
Figure 3: Presents the two main axes of metabolic variation among tropical and temperate plant species, interpreted as chemical defence and leaf longevity.
Figure 4: Compares metabolic and conventional functional traits, showing that they provide largely complementary information.

3. Note anything you think is either especially well done, interesting, or unclear.

*Do this while addressing points (1) and (2) above and then reading the rest of the paper.*

What I found interesting:
-The paper connects metabolomics with plant functional ecology, making complex chemical data easier to understand.
-The authors justify selecting five descriptors by comparing the results with those using all 21 descriptors.
-Using separate tropical and temperate datasets helps examine whether similar patterns appear across different plant groups.
-Comparing metabolic traits with conventional traits shows how metabolomics can provide additional information.

What I found unclear:
-How sensitive are the results to the choice of the five selected descriptors?
-Are the interpretations of chemical defence and leaf longevity sufficiently supported without direct measurements?
-Would the two metabolic axes improve predictions of real ecological processes?
-Could differences in LC-MS methods and uncertain metabolite annotations affect the results?

4. Summarize your thoughts about and understanding of the paper.

*The following very useful suggestions come from the eLife assessment model.*

*Answer these questions:*
- *For whom is this study of interest?*
- *What are the authors' aims?*
- *What did they do (measure/observe/analyze) in what system?*
- *How well does the evidence support the conclusions?*

This study provides a valuable contribution to plant functional ecology by demonstrating how metabolomic information can reveal additional dimensions of plant variation beyond conventional functional traits. The authors present a comprehensive analysis of tropical and temperate plant species, using chemical descriptors and PCA to identify two important dimensions of metabolic variation. The methodology is well structured, and the results provide solid evidence that metabolic traits offer complementary information, although their ecological interpretations would benefit from further validation.

*Reference*
Walker, T. W., Schrodt, F., Allard, P., Defossez, E., Jassey, V. E., Schuman, M. C., Alexander, J. M., Baines, O., Baldy, V., Bardgett, R. D., Capdevila, P., Coley, P. D., Van Dam, N. M., David, B., Descombes, P., Endara, M., Fernandez, C., Forrister, D., Gargallo-Garriga, A., … Peñuelas, J. (2023). Leaf metabolic traits reveal hidden dimensions of plant form and function. Science Advances, 9(35). https://doi.org/10.1126/sciadv.adi4029

 

