"""
Generate a professional PDF report for the Breast Cancer Tumor Classification project.
"""

from fpdf import FPDF
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHARTS_DIR = os.path.join(BASE_DIR, "output_charts")
OUTPUT_PDF = os.path.join(BASE_DIR, "Breast_Cancer_Tumor_Classification_Report.pdf")


class ProjectReport(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 9)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, "Breast Cancer Tumor Classification - ML Project Report", align="C")
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(130, 130, 130)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def chapter_title(self, title):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(30, 80, 160)
        self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(30, 80, 160)
        self.set_line_width(0.8)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(6)

    def section_title(self, title):
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(50, 50, 50)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def body_text(self, text):
        self.set_font("Helvetica", "", 11)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 6.5, text)
        self.ln(3)

    def bullet_point(self, text):
        self.set_font("Helvetica", "", 11)
        self.set_text_color(40, 40, 40)
        self.cell(8)
        self.cell(5, 6.5, "-")
        self.multi_cell(0, 6.5, text)
        self.ln(1)

    def add_image_with_caption(self, image_path, caption, width=180):
        if self.get_y() > 180:
            self.add_page()
        if os.path.exists(image_path):
            x = (210 - width) / 2
            self.image(image_path, x=x, w=width)
            self.ln(3)
            self.set_font("Helvetica", "I", 9)
            self.set_text_color(80, 80, 80)
            self.cell(0, 5, caption, align="C", new_x="LMARGIN", new_y="NEXT")
            self.ln(6)

    def code_block(self, code):
        self.set_font("Courier", "", 9)
        self.set_fill_color(240, 240, 240)
        self.set_text_color(30, 30, 30)
        self.set_draw_color(200, 200, 200)
        x = self.get_x()
        y = self.get_y()
        lines = code.split('\n')
        block_height = len(lines) * 5 + 6
        if y + block_height > 275:
            self.add_page()
        self.rect(10, self.get_y(), 190, block_height)
        self.set_xy(12, self.get_y() + 3)
        for line in lines:
            self.cell(0, 5, line, new_x="LMARGIN", new_y="NEXT")
            self.set_x(12)
        self.ln(6)


def generate_report():
    pdf = ProjectReport()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ======================== COVER PAGE ========================
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(30, 80, 160)
    pdf.cell(0, 15, "Breast Cancer Tumor", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, "Classification", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_font("Helvetica", "", 16)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, "Using Machine Learning Algorithms", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)

    pdf.set_draw_color(30, 80, 160)
    pdf.set_line_width(1)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(10)

    pdf.set_font("Helvetica", "", 13)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 8, "Minor Project Report", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "Machine Learning Internship", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 8, "Submitted By:", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 13)
    pdf.cell(0, 8, "Sandhiya S", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)

    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 8, "Date: June 2026", align="C", new_x="LMARGIN", new_y="NEXT")

    # ======================== TABLE OF CONTENTS ========================
    pdf.add_page()
    pdf.chapter_title("Table of Contents")
    pdf.ln(5)
    toc_items = [
        ("1.", "Introduction", "3"),
        ("2.", "Objective", "4"),
        ("3.", "Dataset Description", "5"),
        ("4.", "Methodology", "6"),
        ("5.", "Implementation (Code & Explanation)", "8"),
        ("6.", "Exploratory Data Analysis (Visualizations)", "12"),
        ("7.", "Model Training & Results", "18"),
        ("8.", "Model Evaluation & Comparison", "20"),
        ("9.", "Observations & Key Findings", "24"),
        ("10.", "Conclusion", "25"),
        ("11.", "Future Scope", "26"),
        ("12.", "References & Tools Used", "27"),
    ]
    for num, title, page in toc_items:
        pdf.set_font("Helvetica", "B" if num in ["1.", "2.", "3."] else "", 12)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(12, 8, num)
        pdf.cell(140, 8, title)
        pdf.cell(0, 8, page, align="R", new_x="LMARGIN", new_y="NEXT")

    # ======================== 1. INTRODUCTION ========================
    pdf.add_page()
    pdf.chapter_title("1. Introduction")

    pdf.body_text(
        "Breast cancer is one of the most common cancers worldwide, affecting millions of people "
        "every year. Early detection and accurate diagnosis are crucial for effective treatment and "
        "improving patient survival rates. Traditionally, doctors diagnose breast tumors by examining "
        "cell samples under a microscope, which can be time-consuming and subject to human error."
    )
    pdf.body_text(
        "Machine Learning (ML) offers a powerful solution to this problem. By training algorithms on "
        "historical patient data, we can build models that automatically classify tumors as either "
        "Malignant (cancerous) or Benign (non-cancerous) with high accuracy. This project demonstrates "
        "how ML can assist medical professionals in making faster and more reliable diagnoses."
    )
    pdf.body_text(
        "In this project, we use the Wisconsin Breast Cancer Dataset, which contains measurements from "
        "569 real patient biopsies. We implement and compare three different ML algorithms - Logistic "
        "Regression, Random Forest, and Support Vector Machine (SVM) - to determine which model "
        "provides the most accurate tumor classification."
    )

    pdf.section_title("1.1 Background")
    pdf.body_text(
        "Breast cancer accounts for approximately 12.5% of all new annual cancer cases worldwide, "
        "making it the most common cancer globally. According to the World Health Organization (WHO), "
        "early detection through screening and timely treatment can significantly reduce mortality rates. "
        "Machine learning-based diagnostic tools can serve as a second opinion for pathologists, "
        "reducing diagnostic errors and enabling faster screening of large patient populations."
    )

    # ======================== 2. OBJECTIVE ========================
    pdf.add_page()
    pdf.chapter_title("2. Objective")

    pdf.body_text("The primary objectives of this project are:")
    pdf.ln(2)

    objectives = [
        "To build a machine learning model that can accurately classify breast tumors as Malignant (cancerous) or Benign (non-cancerous) based on cell measurements.",
        "To perform thorough Exploratory Data Analysis (EDA) to understand the dataset and identify patterns that distinguish cancerous from non-cancerous tumors.",
        "To implement and compare three different ML algorithms: Logistic Regression, Random Forest, and Support Vector Machine (SVM).",
        "To evaluate model performance using industry-standard metrics including Accuracy, Precision, Recall, F1-Score, Confusion Matrix, and ROC-AUC Curve.",
        "To identify which tumor features (measurements) are most important for accurate cancer prediction.",
        "To demonstrate how machine learning can assist in medical diagnosis and potentially save lives through early detection.",
    ]
    for obj in objectives:
        pdf.bullet_point(obj)

    # ======================== 3. DATASET DESCRIPTION ========================
    pdf.add_page()
    pdf.chapter_title("3. Dataset Description")

    pdf.section_title("3.1 About the Dataset")
    pdf.body_text(
        "The Wisconsin Breast Cancer Dataset was created by Dr. William H. Wolberg at the University "
        "of Wisconsin Hospitals, Madison, USA. The dataset contains measurements computed from "
        "digitized images of fine needle aspirate (FNA) biopsies of breast masses. Each record describes "
        "characteristics of the cell nuclei present in the biopsy image."
    )

    pdf.section_title("3.2 Dataset Statistics")
    stats = [
        "Total Samples: 569 patients",
        "Total Features: 30 numerical measurements",
        "Target Variable: Diagnosis (Malignant = 0, Benign = 1)",
        "Malignant Cases: 212 (37.3%)",
        "Benign Cases: 357 (62.7%)",
        "Missing Values: None (clean dataset)",
        "Source: Built into scikit-learn library (sklearn.datasets.load_breast_cancer)",
    ]
    for s in stats:
        pdf.bullet_point(s)

    pdf.section_title("3.3 Features Explanation")
    pdf.body_text(
        "For each tumor, 10 properties of the cell nuclei are measured. For each property, three "
        "statistical values are computed: Mean, Standard Error (SE), and Worst (largest value). "
        "This gives 10 x 3 = 30 features total."
    )
    pdf.ln(2)

    # Feature table
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(30, 80, 160)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(60, 8, "Feature", border=1, fill=True, align="C")
    pdf.cell(130, 8, "Description", border=1, fill=True, align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(40, 40, 40)
    features_table = [
        ("Radius", "Mean distance from center to points on the cell boundary"),
        ("Texture", "Standard deviation of gray-scale values (surface roughness)"),
        ("Perimeter", "Length around the cell boundary"),
        ("Area", "Total area covered by the cell"),
        ("Smoothness", "Local variation in radius lengths"),
        ("Compactness", "Perimeter squared divided by area minus 1"),
        ("Concavity", "Severity of concave (inward) portions of the boundary"),
        ("Concave Points", "Number of concave portions on the boundary"),
        ("Symmetry", "Whether the cell looks the same on both sides"),
        ("Fractal Dimension", "Measure of boundary complexity/irregularity"),
    ]
    for i, (feat, desc) in enumerate(features_table):
        fill = i % 2 == 0
        if fill:
            pdf.set_fill_color(235, 240, 250)
        pdf.cell(60, 7, feat, border=1, fill=fill, align="C")
        pdf.cell(130, 7, desc, border=1, fill=fill, new_x="LMARGIN", new_y="NEXT")

    # ======================== 4. METHODOLOGY ========================
    pdf.add_page()
    pdf.chapter_title("4. Methodology")

    pdf.section_title("4.1 Tools and Technologies Used")
    tools = [
        "Programming Language: Python 3.12",
        "IDE: Visual Studio Code (VS Code)",
        "Libraries: pandas, numpy, scikit-learn, matplotlib, seaborn",
        "Operating System: Windows 11",
    ]
    for t in tools:
        pdf.bullet_point(t)

    pdf.section_title("4.2 Project Workflow")
    pdf.body_text(
        "The project follows a standard machine learning pipeline with the following steps:"
    )

    steps = [
        "Step 1 - Data Collection: Load the Wisconsin Breast Cancer Dataset from scikit-learn's built-in datasets.",
        "Step 2 - Exploratory Data Analysis (EDA): Analyze the dataset using statistical summaries, visualizations (histograms, box plots, scatter plots, heatmaps) to understand feature distributions and correlations.",
        "Step 3 - Data Preprocessing: Split the data into 80% training and 20% testing sets. Apply StandardScaler to normalize all features to a common scale.",
        "Step 4 - Model Training: Train three ML models - Logistic Regression, Random Forest Classifier, and Support Vector Machine (SVM) on the training data.",
        "Step 5 - Model Evaluation: Evaluate each model using Accuracy, Precision, Recall, F1-Score, Confusion Matrix, and ROC-AUC curves.",
        "Step 6 - Comparison & Conclusion: Compare all models and identify the best-performing one.",
    ]
    for step in steps:
        pdf.bullet_point(step)

    pdf.section_title("4.3 Machine Learning Algorithms Used")

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 8, "A) Logistic Regression", new_x="LMARGIN", new_y="NEXT")
    pdf.body_text(
        "Logistic Regression is a simple yet powerful classification algorithm. Despite its name, it is "
        "used for classification (not regression). It works by fitting a sigmoid curve to the data that "
        "maps input features to a probability between 0 and 1. If the probability is above 0.5, the "
        "tumor is classified as Benign; otherwise, it is classified as Malignant."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "B) Random Forest", new_x="LMARGIN", new_y="NEXT")
    pdf.body_text(
        "Random Forest is an ensemble learning method that creates multiple decision trees during "
        "training. Each tree is trained on a random subset of the data and features. For classification, "
        "the final prediction is made by majority voting across all trees. In our project, we use 100 "
        "decision trees. Random Forest also provides feature importance scores, showing which "
        "measurements are most useful for prediction."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "C) Support Vector Machine (SVM)", new_x="LMARGIN", new_y="NEXT")
    pdf.body_text(
        "SVM finds the optimal hyperplane (decision boundary) that separates the two classes with the "
        "maximum margin. It uses a kernel trick (RBF kernel in our case) to handle non-linearly "
        "separable data by mapping it to a higher-dimensional space. SVM is particularly effective "
        "for binary classification tasks like tumor diagnosis."
    )

    # ======================== 5. IMPLEMENTATION ========================
    pdf.add_page()
    pdf.chapter_title("5. Implementation (Code & Explanation)")

    pdf.section_title("5.1 Importing Libraries")
    pdf.body_text("We import all necessary Python libraries for data handling, ML, and visualization:")
    pdf.code_block(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "import seaborn as sns\n"
        "from sklearn.datasets import load_breast_cancer\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.linear_model import LogisticRegression\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.svm import SVC"
    )

    pdf.section_title("5.2 Loading the Dataset")
    pdf.body_text("The dataset is loaded directly from scikit-learn and converted to a DataFrame:")
    pdf.code_block(
        "data = load_breast_cancer()\n"
        "df = pd.DataFrame(data.data, columns=data.feature_names)\n"
        "df['diagnosis'] = data.target\n"
        "df['diagnosis_label'] = df['diagnosis'].map(\n"
        "    {0: 'Malignant', 1: 'Benign'}\n"
        ")"
    )
    pdf.body_text(
        "This creates a table with 569 rows (patients) and 31 columns (30 features + diagnosis). "
        "The diagnosis column uses 0 for Malignant and 1 for Benign tumors."
    )

    pdf.section_title("5.3 Data Splitting and Scaling")
    pdf.body_text(
        "We split the data into 80% training and 20% testing sets using stratified sampling to maintain "
        "the same ratio of Malignant/Benign in both sets:"
    )
    pdf.code_block(
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.2, random_state=42, stratify=y\n"
        ")\n"
        "\n"
        "scaler = StandardScaler()\n"
        "X_train_scaled = scaler.fit_transform(X_train)\n"
        "X_test_scaled = scaler.transform(X_test)"
    )
    pdf.body_text(
        "StandardScaler normalizes each feature to have mean=0 and standard deviation=1. This ensures "
        "that features with large values (like Area ~1000) don't dominate features with small values "
        "(like Smoothness ~0.1)."
    )

    pdf.section_title("5.4 Training the Models")
    pdf.body_text("We train all three models on the scaled training data:")
    pdf.code_block(
        "# Model 1: Logistic Regression\n"
        "lr_model = LogisticRegression(max_iter=10000)\n"
        "lr_model.fit(X_train_scaled, y_train)\n"
        "\n"
        "# Model 2: Random Forest (100 trees)\n"
        "rf_model = RandomForestClassifier(n_estimators=100)\n"
        "rf_model.fit(X_train_scaled, y_train)\n"
        "\n"
        "# Model 3: SVM with RBF kernel\n"
        "svm_model = SVC(kernel='rbf', probability=True)\n"
        "svm_model.fit(X_train_scaled, y_train)"
    )

    pdf.section_title("5.5 Making Predictions and Evaluation")
    pdf.body_text("We predict on the test set and evaluate using multiple metrics:")
    pdf.code_block(
        "y_pred = model.predict(X_test_scaled)\n"
        "\n"
        "# Accuracy, Precision, Recall, F1-Score\n"
        "print(classification_report(y_test, y_pred))\n"
        "\n"
        "# Confusion Matrix\n"
        "cm = confusion_matrix(y_test, y_pred)\n"
        "\n"
        "# ROC Curve and AUC Score\n"
        "fpr, tpr, _ = roc_curve(y_test, y_pred_prob)\n"
        "roc_auc = auc(fpr, tpr)"
    )

    # ======================== 6. EDA VISUALIZATIONS ========================
    pdf.add_page()
    pdf.chapter_title("6. Exploratory Data Analysis (Visualizations)")

    pdf.body_text(
        "Before building ML models, we perform Exploratory Data Analysis (EDA) to understand the "
        "dataset, discover patterns, and identify which features are most useful for classification. "
        "The following visualizations were generated:"
    )

    # Chart 1
    pdf.section_title("6.1 Tumor Distribution")
    pdf.body_text(
        "The dataset contains 357 Benign (62.7%) and 212 Malignant (37.3%) tumors. The data is "
        "slightly imbalanced but not severely, which means our models can learn from both classes "
        "effectively."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "01_diagnosis_distribution.png"),
        "Figure 1: Distribution of Malignant vs Benign tumors in the dataset"
    )

    # Chart 2
    pdf.add_page()
    pdf.section_title("6.2 Feature Correlation with Diagnosis")
    pdf.body_text(
        "This chart shows the top 10 features most correlated with the diagnosis. Features with "
        "strong negative correlation (like worst concave points = -0.794) are the strongest indicators "
        "of malignancy. This tells us that tumor size, boundary irregularity, and concavity are the "
        "most important factors in distinguishing cancerous tumors."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "02_feature_correlation.png"),
        "Figure 2: Top 10 features most correlated with diagnosis"
    )

    # Chart 3
    pdf.add_page()
    pdf.section_title("6.3 Feature Distributions by Diagnosis")
    pdf.body_text(
        "These histograms compare how each key feature is distributed for Malignant vs Benign tumors. "
        "Features like Mean Radius, Mean Area, and Mean Concavity show clear separation between the "
        "two classes, making them valuable for classification. Mean Smoothness shows significant "
        "overlap, meaning it alone cannot reliably distinguish tumor types."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "03_feature_distributions.png"),
        "Figure 3: Distribution of 6 key features for Malignant vs Benign tumors"
    )

    # Chart 4
    pdf.add_page()
    pdf.section_title("6.4 Correlation Heatmap")
    pdf.body_text(
        "The heatmap shows how the top 10 most important features relate to each other and to the "
        "diagnosis. Strong positive correlations (green, near 1.0) indicate features that move together. "
        "For example, mean radius and mean perimeter have a correlation of 0.97, which is expected "
        "since a larger radius naturally means a larger perimeter."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "04_correlation_heatmap.png"),
        "Figure 4: Correlation heatmap of top 10 features and diagnosis"
    )

    # Chart 5
    pdf.add_page()
    pdf.section_title("6.5 Box Plots - Feature Comparison")
    pdf.body_text(
        "Box plots provide a clear comparison of feature ranges between Malignant and Benign tumors. "
        "The plots confirm that Malignant tumors consistently have higher values for radius, area, "
        "perimeter, and concavity. The circles outside the boxes represent outliers - unusual patients "
        "whose measurements fall outside the typical range."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "05_box_plots.png"),
        "Figure 5: Box plots comparing features between Malignant and Benign tumors"
    )

    # Chart 6
    pdf.add_page()
    pdf.section_title("6.6 Scatter Plot - Radius vs Texture")
    pdf.body_text(
        "This scatter plot visualizes the relationship between Mean Radius and Mean Texture for each "
        "patient. Benign tumors (green circles) cluster towards lower radius values, while Malignant "
        "tumors (red X markers) tend to have higher radius values. The overlap in the middle region "
        "represents cases that are harder to classify, highlighting the need for ML algorithms."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "06_scatter_plot.png"),
        "Figure 6: Scatter plot of Mean Radius vs Mean Texture"
    )

    # ======================== 7. MODEL RESULTS ========================
    pdf.add_page()
    pdf.chapter_title("7. Model Training & Results")

    pdf.section_title("7.1 Dataset Split")
    pdf.body_text(
        "The dataset was split into training and testing sets with an 80:20 ratio using stratified "
        "sampling to maintain the class distribution:"
    )
    split_info = [
        "Training Set: 455 samples (used to teach the models)",
        "Testing Set: 114 samples (used to evaluate model performance)",
        "Stratified split ensures both sets have similar Malignant/Benign ratios",
    ]
    for s in split_info:
        pdf.bullet_point(s)

    pdf.section_title("7.2 Model Accuracy Results")
    pdf.ln(2)

    # Results table
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(30, 80, 160)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(70, 9, "Model", border=1, fill=True, align="C")
    pdf.cell(40, 9, "Accuracy", border=1, fill=True, align="C")
    pdf.cell(40, 9, "Correct", border=1, fill=True, align="C")
    pdf.cell(40, 9, "Wrong", border=1, fill=True, align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(40, 40, 40)
    results = [
        ("Logistic Regression", "98.25%", "112 / 114", "2"),
        ("Random Forest", "95.61%", "109 / 114", "5"),
        ("SVM (RBF Kernel)", "98.25%", "112 / 114", "2"),
    ]
    for i, (model, acc, correct, wrong) in enumerate(results):
        fill = i % 2 == 0
        if fill:
            pdf.set_fill_color(235, 240, 250)
        pdf.cell(70, 8, model, border=1, fill=fill, align="C")
        pdf.cell(40, 8, acc, border=1, fill=fill, align="C")
        pdf.cell(40, 8, correct, border=1, fill=fill, align="C")
        pdf.cell(40, 8, wrong, border=1, fill=fill, align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(5)
    pdf.body_text(
        "Both Logistic Regression and SVM achieved the highest accuracy of 98.25%, correctly "
        "classifying 112 out of 114 test samples. Random Forest achieved 95.61% accuracy with "
        "5 misclassifications."
    )

    # Classification reports
    pdf.section_title("7.3 Detailed Classification Reports")

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Logistic Regression:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "              precision    recall  f1-score   support\n"
        "\n"
        "   Malignant       0.98      0.98      0.98        42\n"
        "      Benign       0.99      0.99      0.99        72\n"
        "\n"
        "    accuracy                           0.98       114"
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Random Forest:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "              precision    recall  f1-score   support\n"
        "\n"
        "   Malignant       0.95      0.93      0.94        42\n"
        "      Benign       0.96      0.97      0.97        72\n"
        "\n"
        "    accuracy                           0.96       114"
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "SVM:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "              precision    recall  f1-score   support\n"
        "\n"
        "   Malignant       0.98      0.98      0.98        42\n"
        "      Benign       0.99      0.99      0.99        72\n"
        "\n"
        "    accuracy                           0.98       114"
    )

    # ======================== 8. MODEL EVALUATION ========================
    pdf.add_page()
    pdf.chapter_title("8. Model Evaluation & Comparison")

    # Chart 7
    pdf.section_title("8.1 Accuracy Comparison")
    pdf.body_text(
        "The bar chart below compares the accuracy of all three models. Logistic Regression and SVM "
        "both achieved 98.25%, while Random Forest achieved 95.61%."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "07_model_accuracy_comparison.png"),
        "Figure 7: Model accuracy comparison"
    )

    # Chart 8
    pdf.add_page()
    pdf.section_title("8.2 Confusion Matrices")
    pdf.body_text(
        "Confusion matrices show exactly how many predictions each model got right and wrong. "
        "The diagonal values (top-left and bottom-right) represent correct predictions. "
        "Off-diagonal values represent errors. For medical diagnosis, a False Negative (predicting "
        "Benign when the tumor is actually Malignant) is the most dangerous type of error."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "08_confusion_matrices.png"),
        "Figure 8: Confusion matrices for all three models"
    )

    # Chart 9
    pdf.add_page()
    pdf.section_title("8.3 ROC Curves")
    pdf.body_text(
        "The ROC (Receiver Operating Characteristic) curve plots the True Positive Rate against the "
        "False Positive Rate at various threshold settings. The Area Under the Curve (AUC) summarizes "
        "model performance in a single number. An AUC of 1.0 indicates a perfect model, while 0.5 "
        "indicates random guessing. All three models achieved AUC scores above 0.99, indicating "
        "excellent classification ability."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "09_roc_curves.png"),
        "Figure 9: ROC curves comparing all three models"
    )

    # Chart 10
    pdf.add_page()
    pdf.section_title("8.4 Feature Importance (Random Forest)")
    pdf.body_text(
        "The Random Forest model provides feature importance scores, revealing which measurements "
        "are most useful for prediction. The top 3 most important features are: Worst Area (0.1400), "
        "Worst Concave Points (0.1295), and Worst Radius (0.0977). This aligns with medical knowledge "
        "that tumor size and boundary irregularity are key indicators of malignancy."
    )
    pdf.add_image_with_caption(
        os.path.join(CHARTS_DIR, "10_feature_importance.png"),
        "Figure 10: Top 15 most important features from Random Forest"
    )

    # ======================== 9. OBSERVATIONS ========================
    pdf.add_page()
    pdf.chapter_title("9. Observations & Key Findings")

    findings = [
        "Malignant tumors consistently have larger radius, area, and perimeter values compared to Benign tumors, confirming that cancer cells tend to grow larger.",
        "Concavity and Concave Points are among the strongest predictors of malignancy. Irregular cell boundaries with many indentations are a hallmark of cancerous cells.",
        "Logistic Regression, despite being the simplest model, achieved the joint-highest accuracy (98.25%), demonstrating that a well-prepared dataset can yield excellent results even with simple algorithms.",
        "All three models achieved AUC scores above 0.99, indicating that the features in this dataset provide excellent separability between the two classes.",
        "Feature scaling (StandardScaler) was crucial for Logistic Regression and SVM performance. Without scaling, these models performed significantly worse.",
        "Random Forest provided valuable feature importance rankings, identifying 'worst area' and 'worst concave points' as the two most influential features.",
        "The confusion matrices show that all models make very few errors, with only 1-3 False Negatives (missed cancers) across all models.",
        "Some features like 'smoothness error' and 'texture error' have near-zero correlation with the diagnosis, suggesting they contribute little to classification.",
    ]
    for f in findings:
        pdf.bullet_point(f)

    # ======================== 10. CONCLUSION ========================
    pdf.add_page()
    pdf.chapter_title("10. Conclusion")

    pdf.body_text(
        "This project successfully demonstrates the application of machine learning in medical "
        "diagnosis. We built three classification models to predict whether a breast tumor is "
        "Malignant or Benign based on 30 cell measurements from the Wisconsin Breast Cancer Dataset."
    )
    pdf.body_text(
        "Key outcomes of the project:"
    )
    conclusions = [
        "Logistic Regression and SVM achieved the highest accuracy of 98.25%, correctly classifying 112 out of 114 test samples.",
        "Random Forest achieved 95.61% accuracy while providing valuable feature importance insights.",
        "The most important features for cancer detection are related to tumor size (area, radius, perimeter) and boundary shape (concavity, concave points).",
        "All models achieved AUC scores above 0.99, demonstrating near-perfect classification ability.",
        "The project highlights how ML can serve as a powerful diagnostic aid, potentially reducing human error and enabling faster screening.",
    ]
    for c in conclusions:
        pdf.bullet_point(c)

    pdf.body_text(
        "In conclusion, machine learning provides a reliable and efficient approach to breast cancer "
        "diagnosis. While these models should not replace medical professionals, they can serve as "
        "valuable decision-support tools, providing doctors with a quick and accurate second opinion. "
        "With further development and validation on larger datasets, such systems could be deployed "
        "in clinical settings to assist in early cancer detection and save lives."
    )

    # ======================== 11. FUTURE SCOPE ========================
    pdf.add_page()
    pdf.chapter_title("11. Future Scope")

    pdf.body_text("This project can be extended in several directions:")
    future = [
        "Deep Learning: Implement Convolutional Neural Networks (CNNs) or deep neural networks for potentially higher accuracy on image-based tumor data.",
        "Web Application: Deploy the best model as a web application using Flask or Streamlit, allowing doctors to input tumor measurements and get instant predictions.",
        "Larger Datasets: Train on larger and more diverse datasets to improve model generalization across different patient demographics.",
        "Multi-class Classification: Extend the model to classify different types and stages of cancer, not just Malignant vs Benign.",
        "Real-time Prediction: Integrate the model with medical imaging equipment for real-time tumor classification during biopsies.",
        "Explainable AI: Use techniques like SHAP or LIME to provide detailed explanations for each individual prediction, helping doctors understand why the model made a specific diagnosis.",
    ]
    for f in future:
        pdf.bullet_point(f)

    # ======================== 12. REFERENCES ========================
    pdf.add_page()
    pdf.chapter_title("12. References & Tools Used")

    pdf.section_title("12.1 Dataset Reference")
    pdf.body_text(
        "Wolberg, W.H., Street, W.N., & Mangasarian, O.L. (1995). \"Breast Cancer Wisconsin "
        "(Diagnostic) Data Set.\" UCI Machine Learning Repository. University of Wisconsin Hospitals, "
        "Madison, USA."
    )

    pdf.section_title("12.2 Libraries and Tools")
    tools_ref = [
        "Python 3.12 - Programming Language (python.org)",
        "scikit-learn 1.9.0 - Machine Learning Library (scikit-learn.org)",
        "pandas 2.3.3 - Data Manipulation Library (pandas.pydata.org)",
        "numpy 2.2.6 - Numerical Computing Library (numpy.org)",
        "matplotlib 3.10.6 - Data Visualization Library (matplotlib.org)",
        "seaborn 0.13.2 - Statistical Visualization Library (seaborn.pydata.org)",
        "Visual Studio Code - Integrated Development Environment (code.visualstudio.com)",
    ]
    for t in tools_ref:
        pdf.bullet_point(t)

    pdf.section_title("12.3 Concepts and Algorithms")
    concepts = [
        "Logistic Regression - scikit-learn documentation",
        "Random Forest Classifier - scikit-learn documentation",
        "Support Vector Machine (SVM) - scikit-learn documentation",
        "Confusion Matrix and Classification Metrics - scikit-learn documentation",
        "ROC Curve and AUC - scikit-learn documentation",
        "StandardScaler (Feature Scaling) - scikit-learn documentation",
    ]
    for c in concepts:
        pdf.bullet_point(c)

    # ======================== SAVE PDF ========================
    pdf.output(OUTPUT_PDF)
    print(f"\nPDF Report generated successfully!")
    print(f"Location: {OUTPUT_PDF}")
    print(f"Total pages: {pdf.page_no()}")


if __name__ == "__main__":
    generate_report()
