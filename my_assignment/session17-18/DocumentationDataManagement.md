# Template Documentation and Data Management Plan

## Where do I store my files?
- How and where are my files backed up and archived?
I store in my project files, including raw data, Python scripts, processed data and figures. In my project folder. I will keep a separate backup and archive the final version in the repository.
- How do you ensure that files are never without a backup?
I will regularly copy important project files to a separate storage location and check that the backups are accessible
- How do you ensure that there are back-ups and an archive over the longer term?
I will keep a local copy of the final project, including the scripts, data documentation and results.
- How do you implement version control? https://git-scm.com/book/ms/v2/Getting-Started-About-Version-Control
I will use Git to track changes to my Python scripts and documentation. Meaningful changes will be recorded through commits.

## How are my processes documented?
- Where do you document your / the project’s “data story” so that others can understand? This includes motivation and reasoning, scope, research questions, hypotheses, tests, and essential references and input (appropriately credited and cited).
The Data Story document explains the research question, motivation, methodology, results and conclusions.
- Where do you document any required permission to use or share data and other materials?
The original dataset is publicly available through Dryad. It can be cited through its DOI and check its licence and reuse conditions before redistributing the data.
- Where do you document your exact protocols including all required materials and their sources, models, serial numbers, etc.? (Even if you use “the same” protocol, it might be slightly changed in each case to accommodate specific aspects of the samples or dataset, or you might use a different instrument, etc.)
The analysis procedures are documented in analysis_mtbs.py, including data filtering, RDKit descriptor calculations and PCA. The software packages and their versions will also be recorded.

## How are the integrity and traceability of my data and analyses ensured?
- How do you ensure explicit and reproducible data curation and analysis (ideally using well-documented scripts including environment(s))?
I use Python scripts to process the dataset and generate the figures and PCA results. I will document the required software packages and versions so that the analysis can be repeated.
- How do you ensure the integrity of your raw data, i.e., that raw data are not modified?
I keep the original "mtbs_tropical_annotations.tsv" file unchanged. All data cleaning and processing are performed through scripts, and outputs saved separately.
- How do you make clear which is the current version, which are the raw data, which stage of processing is which, and so on?
I distinguish raw data, scripts, intermediate files and final results using clear file names and folders. Git will help track changes between versions. For example, filename_v1, filename_v2.
- When and how do others check your work for mistakes?
By checking the Python code, data processing steps and reported results.
- When and how do you check whether someone else can reproduce your work?
Test the script with a new clean raw data set to generate a new copy and check whether they are identical.

## How do you make your data and documentation FAIR?
https://www.go-fair.org/fair-principles/

I follow the FAIR principles by citing the original dataset and providing clear documentation (Findable). The original data are available through Dryad, and the analysis files will be provided through the DOI link (Accessible). I use common formats such as CSV, TSV and Python scripts (Interoperable). Finally, I document the methods, software and data sources to support reuse (Reusable).

## How do you ensure compliance with CARE principles / equitable access and benefit-sharing?
https://www.gida-global.org/care
I use the publicly available dataset from Walker et al. (2023) and acknowledge the original researchers and data source. 
