<div align="center">

<picture>
  <source media="(max-width: 600px)" srcset="./assets/profile-banner-mobile.svg">
  <img src="./assets/profile-banner.svg" width="100%" alt="Saad Sahraoui — AI and Data Science Engineering Student at ENSAM Rabat">
</picture>

<h1>Hi, I'm Saad Sahraoui</h1>

**Artificial Intelligence & Data Science Engineering Student**

ENSAM Rabat · Mohammed V University · Morocco · Rabat / Tangier (Tanger)<br>
*Ingénierie Numérique en Data Science, Intelligence Artificielle et Santé Digitale (INDIA)*

I build machine learning prototypes, business intelligence dashboards, and full-stack applications that take data from preparation to analysis, APIs, and user interfaces.

**[Resume PDF][cv] &nbsp; / &nbsp; [Portfolio][portfolio] &nbsp; / &nbsp; [GitHub][github] &nbsp; / &nbsp; [LinkedIn][linkedin] &nbsp; / &nbsp; [Email][email]**

[About me](#about-me) · [Selected work](#featured-projects) · [Technical skills](#tech-stack) · [Activity](#github-activity) · [Contact](#lets-connect)

</div>

## About Me

I’m an engineering student based in **Rabat, Morocco**, specializing in AI and data science at **ENSAM Rabat, Mohammed V University**. My INDIA program brings together Data Science, Artificial Intelligence and Digital Health. I’m interested in industrial computer vision, image processing, business intelligence, customer analytics, data engineering, backend development and software engineering.

My work connects **Artificial Intelligence, Machine Learning & Deep Learning** with practical engineering problems: preparing trustworthy data, comparing models, understanding their limits, and building usable applications. My introductory computer-vision internship at **Eurostyle Systems in Tangier** (summer 2026, two months) focused on gripper selection for injection-molded plastic parts.

I’m seeking **PFA and PFE internship opportunities** where I can contribute to applied AI, data, machine learning, or full-stack projects.

**Languages:** Arabic (native), French (C1), English (B2). **Working approach:** problem solving, teamwork, autonomy and continuous learning, as described in my resume.

## Featured Projects

**Selected academic and personal projects.** Explore the repositories, application previews and evaluation notes below. Data Processing API is documented in my CV; reported metrics include their scientific limits.

1. [MachineGuard AI][machineguard] — industrial AI and current machine-failure detection.
2. [SocketHub-C][sockethub] — native TCP messaging and passive FTP on Windows.
3. [Smart Industrial Maintenance BI][metropt-bi] — historical industrial IoT analytics.
4. [GLCM-Based Texture Classification][glcm] — interpretable texture features and classification.
5. [Gripper Vision AI][gripper] — industrial computer-vision internship prototype.
6. [Customer Segmentation][ml2] — unsupervised customer analytics.
7. [Smart Fraud Detection][fraud] — imbalanced classification, API and dashboard.
8. **Data Processing API** — CV-described backend and ETL project; no public repository verified.
9. [SaadRent backend][rental-backend] / [frontend][rental-frontend] — full-stack car rental MVP.


### MachineGuard AI · Industrial Predictive Maintenance

[![Real application preview — MachineGuard AI · Industrial Predictive Maintenance](./assets/project-previews/machineguard.webp)][machineguard]

As part of a three-student academic project, I completed the data preparation and machine learning contribution for detecting current machine failures from six operating attributes in the synthetic AI4I 2020 dataset. My work covers exploratory analysis of **10,000 observations**, preprocessing fitted only on training data, shared stratified **70/15/15 Train/Validation/Test splits**, and Random Forest / SVM baselines with classification thresholds selected on validation. Random Forest detected **43 of 51 failures (84.31% recall)** on the test set, with **66 false alerts**. The team has now delivered **three TensorFlow/Keras MLP architectures**, their ML/DL comparison, and a **four-page Streamlit application** for benchmark exploration, independent predictions, model performance, and methodology. The selected MLP V1 detected **43 of 51 failures (84.31% recall)** with **68 false alerts**, F1 **0.5309** and ROC-AUC **0.9721**. My data preparation and ML contribution remains distinct from the teammate’s neural-network implementation. The historical test set was previously consulted during development, so these scores are not an independent industrial validation. These results describe a synthetic benchmark; the project does not estimate time to failure or remaining useful life.


[View on GitHub][machineguard] · [Evaluation results][machineguard-results]

**Project tools:** Python, pandas, NumPy, scikit-learn, TensorFlow/Keras, Jupyter, Matplotlib, Seaborn, Streamlit.


### SocketHub-C · TCP Chat & FTP

I built a university network programming project in C11 using WinSock2 on Windows. Four native programs implement a TCP messaging service and a passive FTP service with separate control and data connections. The shared I/O layer handles partial sends and line framing; the FTP server supports environment-configured credentials, file access checks under `ftp_root/`, and uploads without overwriting existing files. PowerShell scripts build the programs and exercise chat exchanges, file transfers, SHA-256 comparisons, and curl interoperability. Designed for local demonstrations, the services run on loopback without encryption.


[View on GitHub][sockethub] · [Architecture][sockethub-architecture] · [Validation notes][sockethub-validation]

**Project tools:** C11, WinSock2, GCC, PowerShell, CMD and curl; TCP sockets, passive FTP, Win32 file APIs.


### Smart Industrial Maintenance BI · MetroPT-3

[![Real application preview — Smart Industrial Maintenance BI · MetroPT-3](./assets/project-previews/metropt.webp)][metropt-bi]

At ENSAM Rabat, I worked with Hassan El Hajjam and Yassine Saddane on a business intelligence project for a railway air compressor. We prepared the MetroPT-3 sensor data with Python and Power Query (M), built a dimensional model, and used DAX across three Power BI dashboard pages covering an overview, sensor monitoring, and incident analysis with OLAP. Of **1,516,948 sensor observations**, **29,954 (1.97%)** fell within the **four documented incident periods**. We documented the work in a LaTeX report and a presentation. These figures describe observations within incident windows, not individually confirmed failures; no MTBF, maintenance-cost saving, or operational predictive model is claimed.


[View on GitHub][metropt-bi] · [Read the report (PDF)][metropt-report]

**Project tools:** Power BI, Power Query (M), DAX, Python, pandas and LaTeX; ETL, dimensional modeling, data visualization and OLAP.

[Presentation (PDF)][metropt-presentation]


### GLCM-Based Texture Classification

[![Real application preview — GLCM-Based Texture Classification](./assets/project-previews/glcm.webp)][glcm]

At ENSAM Rabat, I worked with Hassna Aitiaz on classifying eight DTD texture categories using Gray-Level Co-occurrence Matrices (GLCM). We prepared **944 unique images** with fixed Train/Validation/Test partitions, then extracted **72 features** from six Haralick descriptors, three distances and four orientations after grayscale conversion and quantization to 16 levels. We compared an RBF SVM with Random Forest; the selected SVM achieved **53.50% Test accuracy** and **52.91% macro F1**. An **eight-page Streamlit application** explains the processing pipeline and supports inference when verified historical models are available. Feature-selection and complementary four-class experiments are documented separately.


[View on GitHub][glcm] · [Read the report (PDF)][glcm-report] · [Application guide][glcm-app]

**Project tools:** Python, OpenCV, NumPy, scikit-image, scikit-learn, Matplotlib and Streamlit; image processing, GLCM, feature extraction and texture analysis. The six exported descriptors are ASM, contrast, correlation, variance, inverse difference moment and entropy. Historical inference requires trusted local model artifacts; the application never silently trains replacement models.

[Presentation (PDF)][glcm-presentation]


### Gripper Vision AI · Industrial Gripper Prediction

During my introductory engineering internship at Eurostyle Systems in Tangier, I built a prototype that suggests a gripper type for an injection-molded plastic part from a photo. OpenCV segments the part and extracts shape features for a scikit-learn Random Forest classifier. The Streamlit interface displays the segmentation and the suggested gripper type.


[View on GitHub][gripper]

**Project tools:** Python, OpenCV, scikit-learn and Streamlit. This is an introductory internship prototype, without a claim of industrial validation, robot actuation or performance on internal company data.


### Customer Segmentation · ML2

I compared K-Means, Ward hierarchical clustering, and DBSCAN on six spending variables from the [UCI Wholesale Customers dataset][uci]. K-Means with two clusters offered the best compromise among the tested configurations. Its silhouette score was **0.2903**, compared with **0.2585** for Ward, both evaluated on all 440 customers. DBSCAN scored **0.2885** on the **210 non-noise observations** and classified **52.27%** of customers as noise. PCA was used only to visualize the clusters in two dimensions.


[View on GitHub][ml2]

**Project tools:** Python, pandas, NumPy, scikit-learn, Jupyter, Matplotlib and Seaborn; K-Means, Ward hierarchical clustering, DBSCAN, PCA and silhouette analysis.


### Smart Fraud Detection System

I built a pipeline to compare logistic regression, Random Forest, and XGBoost on imbalanced transaction data. SMOTE is applied to training data. The project includes a FastAPI prediction endpoint and a Streamlit dashboard for exploring the results. In the documented run, Random Forest detected **76 of 95 frauds (80.00% recall)** on **56,746 test transactions**, with **63 false alerts**, F1 **0.6496** and ROC-AUC **0.9806**. The same test set was used to select the model and report scores; these are historical development results, not an untouched external evaluation.


[View on GitHub][fraud]

**Project tools:** Python, pandas, scikit-learn, XGBoost, SMOTE, FastAPI and Streamlit.


## Other Projects

### Data Processing API

As documented in my resume, I built a Laravel REST API with a Python ETL pipeline to prepare data for downstream use. The project uses MySQL indexing and Redis caching to support repeated queries.


**Project tools:** Laravel, Python, MySQL and Redis; REST APIs, ETL, SQL indexing and caching. **No public repository verified.** Source: my resume; implementation not independently audited in a public repository.


### SaadRent · Car Rental System

I built a full-stack rental MVP with a Laravel REST API and a React frontend. Customers can browse vehicles and manage reservations, while administrators manage inventory and bookings through a separate dashboard. The API uses JWT authentication.


View on GitHub · [Backend][rental-backend] · [Frontend][rental-frontend]

**Verified lockfiles:** React **19.2.5**, React Router **7.14.2**, Tailwind CSS **3.4.19**, Laravel **11.51.0** and MySQL with JWT authentication. Bootstrap **5.3.8** remains a frontend dependency; the current visual layer uses Tailwind CSS.


## Tech Stack

My toolkit is organized by **documented project use**, **academic/CV-listed exposure**, and **current learning focus**. Brand logos are local SVG assets; concepts without a relevant official mark use typographic labels.

### Used in documented projects

<p>
<img src="./assets/tech-panels/data-science.svg" width="420" alt="Data science and ML: NumPy, pandas, scikit-learn, Matplotlib, Seaborn and Jupyter">
<img src="./assets/tech-panels/vision-learning.svg" width="420" alt="Computer vision and neural networks: OpenCV, TensorFlow, Keras, scikit-image, GLCM and MLP/ANN">
</p>

**Data Science & Scientific Computing:** NumPy, pandas, scikit-learn, Matplotlib, Seaborn and Jupyter Notebook. **Machine Learning:** supervised and unsupervised learning, classification, regression, clustering, feature engineering and model evaluation. **Image Processing & Computer Vision:** OpenCV, scikit-image, GLCM, Haralick descriptors, feature extraction and texture analysis. **Deep Learning & Neural Networks:** feed-forward artificial neural networks (ANN/MLP) implemented with TensorFlow/Keras in MachineGuard AI.

<p>
<img src="./assets/tech-panels/business-intelligence.svg" width="420" alt="Business intelligence: Power BI, Power Query, DAX, ETL, data modeling and OLAP">
<img src="./assets/tech-panels/web.svg" width="420" alt="Web and APIs: React, Laravel, FastAPI, Streamlit, Tailwind CSS and Bootstrap">
</p>

**Business Intelligence & Data Analytics:** Microsoft Power BI, DAX, Power Query (M), ETL, dimensional data modeling, data visualization and OLAP. **Web & Backend Development:** React, Laravel, FastAPI, Streamlit, REST APIs, Tailwind CSS, HTML5, CSS3, JavaScript, PHP and Bootstrap.

<p>
<img src="./assets/tech-panels/languages.svg" width="420" alt="Programming: Python, C, JavaScript, PHP and SQL in projects; Java and C++ from the academic/prior-profile toolkit">
<img src="./assets/tech-panels/databases-tools.svg" width="420" alt="Engineering toolkit: MySQL, Redis, Git, GitHub and VS Code; Linux is CV-listed exposure">
</p>

**Project languages and tools:** Python, C11, JavaScript, PHP, SQL, MySQL, Redis, Git, GitHub and VS Code. **Network programming:** TCP sockets, WinSock2, passive FTP, Win32 file APIs, GCC, PowerShell, CMD and curl. These are local demonstrations with documented limitations, not encrypted production services.

### Academic practice, CV-listed exposure & continued learning

<img src="./assets/tech-panels/academic.svg" width="420" alt="Academic and CV-listed exposure: MongoDB, Cassandra, Oracle PL/SQL, Angular, Docker, HTML and CSS">

**Java and C++** were already listed in my academic profile. **MongoDB, Oracle PL/SQL, Angular, Docker, Linux, Agile, UML, object-oriented programming and MVC** are CV-listed exposure; this does not imply industrial deployment experience. **Cassandra** appears in my academic data-engineering portfolio. **Current learning focus:** strengthening neural-network evaluation, computer vision and the engineering of reproducible ML applications through the projects above.

<details>
<summary>Original badges, technology references and visual archive — preserved</summary>

The original badge references and grouped technology visuals remain available below. They are a supplementary visual archive, not additional evidence of production expertise. The categorized descriptions above clarify their scope.

[![Download My Resume (PDF)][badge-cv]][cv] [![Email][badge-email]][email] [![GitHub][badge-github]][github] [![LinkedIn][badge-linkedin]][linkedin] [![Portfolio][badge-portfolio]][portfolio]

![Python][tech-python] ![pandas][tech-pandas] ![NumPy][tech-numpy] ![scikit-learn][tech-scikit-learn] ![Jupyter][tech-jupyter] ![Matplotlib][tech-matplotlib]

![C11][tech-c] ![WinSock2][tech-winsock] ![GCC][tech-gcc] ![PowerShell][tech-powershell] ![CMD][tech-cmd] ![curl][tech-curl]

![Power BI][tech-powerbi] ![Power Query (M)][tech-power-query] ![DAX][tech-dax] ![Python][tech-python] ![pandas][tech-pandas] ![LaTeX][tech-latex]

![Python][tech-python] ![OpenCV][tech-opencv] ![NumPy][tech-numpy] ![scikit-image][tech-scikit-image] ![scikit-learn][tech-scikit-learn] ![Matplotlib][tech-matplotlib] ![Streamlit][tech-streamlit]

![Python][tech-python] ![OpenCV][tech-opencv] ![scikit-learn][tech-scikit-learn] ![Streamlit][tech-streamlit]

![Python][tech-python] ![pandas][tech-pandas] ![NumPy][tech-numpy] ![scikit-learn][tech-scikit-learn] ![Jupyter][tech-jupyter]

![Python][tech-python] ![scikit-learn][tech-scikit-learn] ![XGBoost][tech-xgboost] ![FastAPI][tech-fastapi] ![Streamlit][tech-streamlit]

![Laravel][tech-laravel] ![Python][tech-python] ![MySQL][tech-mysql] ![Redis][tech-redis]

![Laravel][tech-laravel] ![React][tech-react] ![MySQL][tech-mysql] ![Bootstrap][tech-bootstrap]

### Original technology references

| Area | Tools |
| --- | --- |
| **Business Intelligence & Reporting** | ![Power BI][tech-powerbi] ![Power Query (M)][tech-power-query] ![DAX][tech-dax] ![LaTeX][tech-latex] |
| **Programming** | <img height="28" src="https://skillicons.dev/icons?i=python,java,c,cpp,js&amp;theme=dark" alt="Python, Java, C, C++, JavaScript"> <img height="28" src="https://img.shields.io/badge/SQL-0E7490?style=for-the-badge" alt="SQL"><br>Python, Java, C, C++, JavaScript, SQL |
| **Machine Learning & Data Science** | <img height="28" src="https://skillicons.dev/icons?i=sklearn,opencv&amp;theme=dark" alt="scikit-learn and OpenCV"> <img height="28" src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/pandas/pandas-original.svg" alt="pandas"> <img height="28" src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/numpy/numpy-original.svg" alt="NumPy"> <img height="28" src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/jupyter/jupyter-original.svg" alt="Jupyter"> <img height="28" src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/matplotlib/matplotlib-original.svg" alt="Matplotlib"> <img height="28" src="https://img.shields.io/badge/XGBoost-6941C6?style=for-the-badge" alt="XGBoost"><br>scikit-learn, pandas, NumPy, OpenCV, XGBoost, Jupyter, Matplotlib |
| **Backend & Frontend** | <img height="28" src="https://skillicons.dev/icons?i=laravel,php,react,angular,html,css,bootstrap&amp;theme=dark" alt="Laravel, PHP, React, Angular, HTML5, CSS3, Bootstrap"><br>Laravel, PHP, React, Angular, HTML5, CSS3, Bootstrap |
| **Databases** | <img height="28" src="https://skillicons.dev/icons?i=mysql,mongodb,redis&amp;theme=dark" alt="MySQL, MongoDB, Redis"><br>MySQL, MongoDB, Redis |
| **Network Programming** | ![C11][tech-c] ![WinSock2][tech-winsock] ![GCC][tech-gcc] ![PowerShell][tech-powershell] ![CMD][tech-cmd] ![curl][tech-curl]<br>TCP sockets, passive FTP, Win32 file APIs, Windows terminal workflows |
| **Developer Tools** | <img height="28" src="https://skillicons.dev/icons?i=git,github,docker,vscode,linux&amp;theme=dark" alt="Git, GitHub, Docker, VS Code, Linux"><br>Git, GitHub, Docker, VS Code, Linux |

<img src="./assets/profile-banner.original.svg" width="100%" alt="Original profile banner, preserved before redesign">

</details>


## Certifications

[![DataCamp](https://img.shields.io/badge/DataCamp-05192D?style=flat-square&logo=datacamp&logoColor=03EF62)](https://www.datacamp.com/courses/supervised-learning-with-scikit-learn)

**[Supervised Learning with scikit-learn](https://www.datacamp.com/courses/supervised-learning-with-scikit-learn)**

November 14, 2026 &middot; 4 hours

## GitHub Activity

<div align="center">

[![Profile views][badge-views]][github] [![GitHub followers][badge-followers]][followers]

<img width="292" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=saadshr&amp;theme=tokyonight" alt="GitHub activity summary">
<img width="292" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=saadshr&amp;theme=tokyonight" alt="Top languages by repository count">

<img width="495" src="https://streak-stats.demolab.com/?user=saadshr&amp;theme=tokyonight&amp;disable_animations=true" alt="GitHub contribution streak">

</div>

<sub>Views are tracked by Komarev. The activity summary and language ranking come from GitHub Profile Summary Cards, and the streak comes from GitHub Readme Streak Stats.</sub>

[GitHub profile and contributions][github] · [Public repositories][repositories]

### 🏆 GitHub Trophies

<div align="center">

[![GitHub trophies for saadshr](https://trophy.ryglcloud.net/?username=saadshr&theme=tokyonight&no-frame=true&column=4&margin-w=10&margin-h=10)](https://github.com/ryo-ma/github-profile-trophy)

</div>

## Resume & Professional Profile

My resume covers my engineering education, technical skills, and selected projects for PFA and PFE internship opportunities.

[![Download My Resume (PDF)][badge-cv]][cv]

### ✍️ Random Dev Quote

<div align="center">

[![Random Dev Quote](https://quotes-github-readme.vercel.app/api?type=vertical&theme=tokyonight)](https://github.com/PiyushSuthar/github-readme-quotes)

</div>

### Contribution Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/contribution-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/contribution-snake.svg">
  <img src="./assets/contribution-snake.svg" alt="Animated snake moving through Saad Sahraoui's GitHub contribution graph" width="100%">
</picture>

</div>

<sub>Generated from my GitHub contributions and refreshed daily with [Platane/snk](https://github.com/Platane/snk).</sub>

## Let’s Connect

[![Email][badge-email]][email] [![LinkedIn][badge-linkedin]][linkedin] [![GitHub][badge-github]][github] [![Download My Resume (PDF)][badge-cv]][cv]

[cv]: ./saad_sahraoui_cv.pdf
[email]: mailto:saad20azmm@gmail.com
[github]: https://github.com/saadshr
[linkedin]: https://www.linkedin.com/in/saad-sahraoui/
[portfolio]: https://saadshr.github.io/
[followers]: https://github.com/saadshr?tab=followers
[repositories]: https://github.com/saadshr?tab=repositories
[machineguard]: https://github.com/saadshr/machineguard-ai
[machineguard-results]: https://github.com/saadshr/machineguard-ai#resultats
[sockethub]: https://github.com/saadshr/socket-network-programming
[sockethub-architecture]: https://github.com/saadshr/socket-network-programming/blob/main/docs/architecture.md
[sockethub-validation]: https://github.com/saadshr/socket-network-programming/blob/main/tests/validation.md
[metropt-bi]: https://github.com/saadshr/smart-industrial-maintenance-bi
[metropt-report]: https://github.com/saadshr/smart-industrial-maintenance-bi/blob/main/BI_MetroPT_Report/output/BI_MetroPT_Report.pdf
[glcm]: https://github.com/saadshr/glcm-texture-classification
[glcm-report]: https://github.com/saadshr/glcm-texture-classification/blob/main/rapport/rapport_glcm.pdf
[glcm-app]: https://github.com/saadshr/glcm-texture-classification/blob/main/docs/phase09_streamlit.md
[gripper]: https://github.com/saadshr/gripper-vision-ai
[ml2]: https://github.com/saadshr/ml2-customer-segmentation
[fraud]: https://github.com/saadshr/fraud_detection
[rental-backend]: https://github.com/saadshr/carrental-backend
[rental-frontend]: https://github.com/saadshr/carrental-frontend
[uci]: https://archive.ics.uci.edu/dataset/292/wholesale+customers

[badge-cv]: https://img.shields.io/badge/Download%20My%20Resume%20%28PDF%29-125CB9?style=for-the-badge
[badge-email]: https://img.shields.io/badge/Email-A9420C?style=for-the-badge&logo=gmail&logoColor=white
[badge-github]: https://img.shields.io/badge/GitHub-6941C6?style=for-the-badge&logo=github&logoColor=white
[badge-linkedin]: https://img.shields.io/badge/LinkedIn-0E7490?style=for-the-badge
[badge-portfolio]: https://img.shields.io/badge/Portfolio-176B53?style=for-the-badge
[badge-views]: https://komarev.com/ghpvc/?username=saadshr&label=Profile%20Views&color=5B36A8&style=flat-square
[badge-followers]: https://img.shields.io/github/followers/saadshr?label=Followers&logo=github&color=125CB9&style=flat-square

[tech-python]: https://img.shields.io/badge/Python-125CB9?style=flat-square&logo=python&logoColor=white
[tech-powerbi]: https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=111111
[tech-power-query]: https://img.shields.io/badge/Power%20Query%20(M)-176B53?style=flat-square
[tech-dax]: https://img.shields.io/badge/DAX-6941C6?style=flat-square
[tech-latex]: https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white
[tech-opencv]: https://img.shields.io/badge/OpenCV-176B53?style=flat-square&logo=opencv&logoColor=white
[tech-scikit-image]: https://img.shields.io/badge/scikit--image-176B53?style=flat-square
[tech-matplotlib]: https://img.shields.io/badge/Matplotlib-125CB9?style=flat-square
[tech-scikit-learn]: https://img.shields.io/badge/scikit--learn-A9420C?style=flat-square&logo=scikitlearn&logoColor=white
[tech-streamlit]: https://img.shields.io/badge/Streamlit-A63661?style=flat-square&logo=streamlit&logoColor=white
[tech-pandas]: https://img.shields.io/badge/pandas-6941C6?style=flat-square&logo=pandas&logoColor=white
[tech-numpy]: https://img.shields.io/badge/NumPy-0E7490?style=flat-square&logo=numpy&logoColor=white
[tech-jupyter]: https://img.shields.io/badge/Jupyter-A9420C?style=flat-square&logo=jupyter&logoColor=white
[tech-xgboost]: https://img.shields.io/badge/XGBoost-6941C6?style=flat-square
[tech-fastapi]: https://img.shields.io/badge/FastAPI-176B53?style=flat-square&logo=fastapi&logoColor=white
[tech-laravel]: https://img.shields.io/badge/Laravel-A63661?style=flat-square&logo=laravel&logoColor=white
[tech-mysql]: https://img.shields.io/badge/MySQL-125CB9?style=flat-square&logo=mysql&logoColor=white
[tech-redis]: https://img.shields.io/badge/Redis-A9420C?style=flat-square&logo=redis&logoColor=white
[tech-react]: https://img.shields.io/badge/React-0E7490?style=flat-square&logo=react&logoColor=white
[tech-bootstrap]: https://img.shields.io/badge/Bootstrap-6941C6?style=flat-square&logo=bootstrap&logoColor=white

[tech-c]: https://img.shields.io/badge/C11-00599C?style=flat-square&logo=c&logoColor=white
[tech-winsock]: https://img.shields.io/badge/WinSock2-0078D4?style=flat-square
[tech-gcc]: https://img.shields.io/badge/GCC-A42E2B?style=flat-square&logo=gnu&logoColor=white
[tech-powershell]: https://img.shields.io/badge/PowerShell-5391FE?style=flat-square
[tech-cmd]: https://img.shields.io/badge/CMD-181717?style=flat-square
[tech-curl]: https://img.shields.io/badge/curl-073551?style=flat-square&logo=curl&logoColor=white

[metropt-presentation]: https://github.com/saadshr/smart-industrial-maintenance-bi/blob/main/presentation_pfe/output/SMART%20INDUSTRIAL%20MAINTENANCE%20%E2%80%94%20Version%20finale%E2%80%94.pdf
[glcm-presentation]: https://github.com/saadshr/glcm-texture-classification/blob/main/docs/presentation_final/presentation_glcm_ensam_finale.pdf
