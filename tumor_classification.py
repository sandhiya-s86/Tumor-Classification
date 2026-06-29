"""
=============================================================================
  BREAST CANCER TUMOR CLASSIFICATION USING MACHINE LEARNING
  ----------------------------------------------------------
  Project: Minor Project - ML Internship
  Topic  : Predicting whether a breast tumor is MALIGNANT or BENIGN
  Dataset: Wisconsin Breast Cancer Dataset (built into scikit-learn)
  Models : Logistic Regression, Random Forest, Support Vector Machine (SVM)
=============================================================================
"""

# ======================== STEP 1: IMPORT LIBRARIES ========================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    classification_report, confusion_matrix,
    accuracy_score, roc_curve, auc, roc_auc_score
)
import warnings
warnings.filterwarnings('ignore')

# Set beautiful plot style
import matplotlib
matplotlib.use('Agg')  # Save charts without blocking
sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams['figure.dpi'] = 120
plt.rcParams['font.size'] = 11

# Create output folder for saving charts
import os
output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output_charts")
os.makedirs(output_dir, exist_ok=True)

print("=" * 65)
print("  BREAST CANCER TUMOR CLASSIFICATION")
print("  Predicting Malignant vs Benign Tumors using Machine Learning")
print("=" * 65)


# ======================== STEP 2: LOAD THE DATASET ========================
print("\n[STEP 2] Loading the Breast Cancer Wisconsin Dataset...")
data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['diagnosis'] = data.target  # 0 = Malignant, 1 = Benign

# Map target to readable labels
df['diagnosis_label'] = df['diagnosis'].map({0: 'Malignant', 1: 'Benign'})

print(f"   Total samples   : {len(df)}")
print(f"   Total features  : {len(data.feature_names)}")
print(f"   Malignant tumors: {(df['diagnosis'] == 0).sum()}")
print(f"   Benign tumors   : {(df['diagnosis'] == 1).sum()}")
print(f"\n   First 5 rows of the dataset:")
print(df.head().to_string())


# ======================== STEP 3: EXPLORATORY DATA ANALYSIS ========================
print("\n[STEP 3] Performing Exploratory Data Analysis (EDA)...")

# --- Chart 1: Diagnosis Distribution (Pie + Bar) ---
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Pie Chart
colors = ['#FF6B6B', '#4ECDC4']
counts = df['diagnosis_label'].value_counts()
axes[0].pie(counts, labels=counts.index, autopct='%1.1f%%', colors=colors,
            startangle=90, explode=(0.05, 0.05), shadow=True,
            textprops={'fontsize': 13, 'fontweight': 'bold'})
axes[0].set_title('Tumor Distribution (Pie Chart)', fontsize=14, fontweight='bold')

# Bar Chart
bars = axes[1].bar(counts.index, counts.values, color=colors, edgecolor='black', linewidth=1.2)
for bar, count in zip(bars, counts.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                 str(count), ha='center', fontsize=13, fontweight='bold')
axes[1].set_title('Tumor Distribution (Bar Chart)', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Count', fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "01_diagnosis_distribution.png"), bbox_inches='tight')
plt.close()
print("   Saved: 01_diagnosis_distribution.png")


# --- Chart 2: Top 10 Feature Correlations with Diagnosis ---
correlation = df.drop('diagnosis_label', axis=1).corr()['diagnosis'].drop('diagnosis').sort_values()
top_features = pd.concat([correlation.head(5), correlation.tail(5)])

fig, ax = plt.subplots(figsize=(12, 6))
colors_corr = ['#FF6B6B' if v < 0 else '#4ECDC4' for v in top_features.values]
bars = ax.barh(top_features.index, top_features.values, color=colors_corr, edgecolor='black')
ax.set_title('Top 10 Features Most Correlated with Diagnosis', fontsize=14, fontweight='bold')
ax.set_xlabel('Correlation Coefficient', fontsize=12)
ax.axvline(x=0, color='black', linewidth=0.8)
for bar, val in zip(bars, top_features.values):
    ax.text(val + 0.01 if val > 0 else val - 0.05, bar.get_y() + bar.get_height()/2,
            f'{val:.3f}', va='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "02_feature_correlation.png"), bbox_inches='tight')
plt.close()
print("   Saved: 02_feature_correlation.png")


# --- Chart 3: Distribution of Key Features by Diagnosis ---
key_features = ['mean radius', 'mean texture', 'mean perimeter', 'mean area',
                'mean smoothness', 'mean concavity']

fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()

for i, feature in enumerate(key_features):
    for label, color in zip(['Malignant', 'Benign'], ['#FF6B6B', '#4ECDC4']):
        subset = df[df['diagnosis_label'] == label][feature]
        axes[i].hist(subset, bins=25, alpha=0.7, label=label, color=color, edgecolor='black')
    axes[i].set_title(feature.title(), fontsize=13, fontweight='bold')
    axes[i].legend(fontsize=10)
    axes[i].set_xlabel('Value')
    axes[i].set_ylabel('Count')

fig.suptitle('Distribution of Key Features: Malignant vs Benign', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "03_feature_distributions.png"), bbox_inches='tight')
plt.close()
print("   Saved: 03_feature_distributions.png")


# --- Chart 4: Correlation Heatmap (Top 10 Features) ---
top_10_features = correlation.abs().sort_values(ascending=False).head(10).index.tolist()
top_10_features.append('diagnosis')

fig, ax = plt.subplots(figsize=(12, 10))
heatmap_data = df[top_10_features].corr()
mask = np.triu(np.ones_like(heatmap_data, dtype=bool))
sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='RdYlGn', mask=mask,
            square=True, linewidths=1, ax=ax, vmin=-1, vmax=1,
            annot_kws={'size': 9, 'fontweight': 'bold'})
ax.set_title('Correlation Heatmap (Top 10 Features + Diagnosis)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "04_correlation_heatmap.png"), bbox_inches='tight')
plt.close()
print("   Saved: 04_correlation_heatmap.png")


# --- Chart 5: Box Plots ---
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()

for i, feature in enumerate(key_features):
    sns.boxplot(x='diagnosis_label', y=feature, data=df, ax=axes[i],
                palette={'Malignant': '#FF6B6B', 'Benign': '#4ECDC4'}, linewidth=1.5)
    axes[i].set_title(feature.title(), fontsize=13, fontweight='bold')
    axes[i].set_xlabel('')

fig.suptitle('Box Plots: Feature Comparison (Malignant vs Benign)', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "05_box_plots.png"), bbox_inches='tight')
plt.close()
print("   Saved: 05_box_plots.png")


# --- Chart 6: Scatter Plot - Mean Radius vs Mean Texture ---
fig, ax = plt.subplots(figsize=(10, 7))
for label, color, marker in zip(['Malignant', 'Benign'], ['#FF6B6B', '#4ECDC4'], ['X', 'o']):
    subset = df[df['diagnosis_label'] == label]
    ax.scatter(subset['mean radius'], subset['mean texture'], c=color,
               label=label, alpha=0.7, edgecolors='black', s=60, marker=marker)
ax.set_xlabel('Mean Radius', fontsize=13)
ax.set_ylabel('Mean Texture', fontsize=13)
ax.set_title('Scatter Plot: Mean Radius vs Mean Texture', fontsize=14, fontweight='bold')
ax.legend(fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "06_scatter_plot.png"), bbox_inches='tight')
plt.close()
print("   Saved: 06_scatter_plot.png")


# ======================== STEP 4: DATA PREPARATION ========================
print("\n[STEP 4] Preparing the Data for Machine Learning...")

# Select features (X) and target (y)
X = df[data.feature_names]
y = df['diagnosis']

# Split into training (80%) and testing (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"   Training samples: {len(X_train)}")
print(f"   Testing samples : {len(X_test)}")

# Standardize features (scale them to similar range)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("   Feature scaling completed (StandardScaler)")


# ======================== STEP 5: TRAIN MULTIPLE MODELS ========================
print("\n[STEP 5] Training 3 Machine Learning Models...")

# Model 1: Logistic Regression
print("\n   --- Model 1: Logistic Regression ---")
lr_model = LogisticRegression(max_iter=10000, random_state=42)
lr_model.fit(X_train_scaled, y_train)
lr_pred = lr_model.predict(X_test_scaled)
lr_prob = lr_model.predict_proba(X_test_scaled)[:, 1]
lr_accuracy = accuracy_score(y_test, lr_pred) * 100
print(f"   Accuracy: {lr_accuracy:.2f}%")

# Model 2: Random Forest
print("\n   --- Model 2: Random Forest ---")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train_scaled, y_train)
rf_pred = rf_model.predict(X_test_scaled)
rf_prob = rf_model.predict_proba(X_test_scaled)[:, 1]
rf_accuracy = accuracy_score(y_test, rf_pred) * 100
print(f"   Accuracy: {rf_accuracy:.2f}%")

# Model 3: Support Vector Machine (SVM)
print("\n   --- Model 3: Support Vector Machine (SVM) ---")
svm_model = SVC(kernel='rbf', probability=True, random_state=42)
svm_model.fit(X_train_scaled, y_train)
svm_pred = svm_model.predict(X_test_scaled)
svm_prob = svm_model.predict_proba(X_test_scaled)[:, 1]
svm_accuracy = accuracy_score(y_test, svm_pred) * 100
print(f"   Accuracy: {svm_accuracy:.2f}%")


# ======================== STEP 6: MODEL EVALUATION ========================
print("\n[STEP 6] Evaluating and Comparing All Models...")

# --- Chart 7: Model Accuracy Comparison ---
models = ['Logistic\nRegression', 'Random\nForest', 'SVM']
accuracies = [lr_accuracy, rf_accuracy, svm_accuracy]
bar_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(models, accuracies, color=bar_colors, edgecolor='black', linewidth=1.5, width=0.5)
for bar, acc in zip(bars, accuracies):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'{acc:.2f}%', ha='center', fontsize=14, fontweight='bold')
ax.set_ylim(90, 102)
ax.set_ylabel('Accuracy (%)', fontsize=13)
ax.set_title('Model Accuracy Comparison', fontsize=16, fontweight='bold')
ax.axhline(y=100, color='gray', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "07_model_accuracy_comparison.png"), bbox_inches='tight')
plt.close()
print("   Saved: 07_model_accuracy_comparison.png")


# --- Chart 8: Confusion Matrices for All Models ---
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
model_names = ['Logistic Regression', 'Random Forest', 'SVM']
predictions = [lr_pred, rf_pred, svm_pred]
cm_colors = ['Reds', 'Greens', 'Blues']

for ax, name, pred, cmap in zip(axes, model_names, predictions, cm_colors):
    cm = confusion_matrix(y_test, pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap=cmap, ax=ax, linewidths=2,
                xticklabels=['Malignant', 'Benign'],
                yticklabels=['Malignant', 'Benign'],
                annot_kws={'size': 16, 'fontweight': 'bold'})
    ax.set_title(name, fontsize=14, fontweight='bold')
    ax.set_xlabel('Predicted', fontsize=12)
    ax.set_ylabel('Actual', fontsize=12)

fig.suptitle('Confusion Matrices for All Models', fontsize=16, fontweight='bold', y=1.03)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "08_confusion_matrices.png"), bbox_inches='tight')
plt.close()
print("   Saved: 08_confusion_matrices.png")


# --- Chart 9: ROC Curves for All Models ---
fig, ax = plt.subplots(figsize=(10, 8))

for name, prob, color in zip(model_names, [lr_prob, rf_prob, svm_prob],
                              ['#FF6B6B', '#4ECDC4', '#45B7D1']):
    fpr, tpr, _ = roc_curve(y_test, prob)
    roc_auc = auc(fpr, tpr)
    ax.plot(fpr, tpr, color=color, linewidth=2.5, label=f'{name} (AUC = {roc_auc:.4f})')

ax.plot([0, 1], [0, 1], 'k--', linewidth=1, label='Random Guess (AUC = 0.50)')
ax.set_xlabel('False Positive Rate', fontsize=13)
ax.set_ylabel('True Positive Rate', fontsize=13)
ax.set_title('ROC Curves - All Models Comparison', fontsize=16, fontweight='bold')
ax.legend(fontsize=12, loc='lower right')
ax.set_xlim([-0.02, 1.02])
ax.set_ylim([-0.02, 1.02])
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "09_roc_curves.png"), bbox_inches='tight')
plt.close()
print("   Saved: 09_roc_curves.png")


# --- Chart 10: Feature Importance (Random Forest) ---
feature_importance = pd.Series(rf_model.feature_importances_, index=data.feature_names)
top_15_importance = feature_importance.sort_values(ascending=True).tail(15)

fig, ax = plt.subplots(figsize=(12, 8))
colors_imp = plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(top_15_importance)))
bars = ax.barh(top_15_importance.index, top_15_importance.values,
               color=colors_imp, edgecolor='black', linewidth=0.8)
ax.set_xlabel('Importance Score', fontsize=13)
ax.set_title('Top 15 Most Important Features (Random Forest)', fontsize=14, fontweight='bold')
for bar, val in zip(bars, top_15_importance.values):
    ax.text(val + 0.002, bar.get_y() + bar.get_height()/2,
            f'{val:.4f}', va='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "10_feature_importance.png"), bbox_inches='tight')
plt.close()
print("   Saved: 10_feature_importance.png")


# ======================== STEP 7: DETAILED CLASSIFICATION REPORTS ========================
print("\n[STEP 7] Detailed Classification Reports:")

for name, pred in zip(model_names, predictions):
    print(f"\n   {'='*50}")
    print(f"   {name}")
    print(f"   {'='*50}")
    print(classification_report(y_test, pred, target_names=['Malignant', 'Benign']))


# ======================== STEP 8: PREDICTION ON NEW DATA ========================
print("\n[STEP 8] Testing Prediction on Sample Data...")

# Take a sample from the test set
sample = X_test.iloc[0:5]
sample_scaled = scaler.transform(sample)

print("\n   Predictions on 5 sample tumors:")
print(f"   {'Sample':<10} {'Actual':<15} {'LR Prediction':<18} {'RF Prediction':<18} {'SVM Prediction'}")
print(f"   {'-'*75}")

for i in range(5):
    actual = "Malignant" if y_test.iloc[i] == 0 else "Benign"
    lr_p = "Malignant" if lr_model.predict(sample_scaled[i:i+1])[0] == 0 else "Benign"
    rf_p = "Malignant" if rf_model.predict(sample_scaled[i:i+1])[0] == 0 else "Benign"
    svm_p = "Malignant" if svm_model.predict(sample_scaled[i:i+1])[0] == 0 else "Benign"
    print(f"   {i+1:<10} {actual:<15} {lr_p:<18} {rf_p:<18} {svm_p}")


# ======================== FINAL SUMMARY ========================
print("\n" + "=" * 65)
print("  FINAL RESULTS SUMMARY")
print("=" * 65)

best_model = model_names[np.argmax(accuracies)]
best_accuracy = max(accuracies)

print(f"""
   Models Trained:
   1. Logistic Regression  : {lr_accuracy:.2f}% accuracy
   2. Random Forest        : {rf_accuracy:.2f}% accuracy
   3. Support Vector Machine: {svm_accuracy:.2f}% accuracy

   Best Model: {best_model} with {best_accuracy:.2f}% accuracy

   Total Charts Generated: 10 (saved in 'output_charts' folder)

   Dataset: Wisconsin Breast Cancer Dataset
   Total Samples: {len(df)} | Features: {len(data.feature_names)}
   Training Set: {len(X_train)} | Test Set: {len(X_test)}
""")
print("=" * 65)
print("  Project completed successfully!")
print("=" * 65)


# Save results summary to a text file
with open(os.path.join(output_dir, "results_summary.txt"), "w") as f:
    f.write("BREAST CANCER TUMOR CLASSIFICATION - RESULTS SUMMARY\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Dataset: Wisconsin Breast Cancer Dataset\n")
    f.write(f"Total Samples: {len(df)} | Features: {len(data.feature_names)}\n")
    f.write(f"Training Set: {len(X_train)} | Test Set: {len(X_test)}\n\n")
    f.write(f"Model Accuracies:\n")
    f.write(f"  1. Logistic Regression  : {lr_accuracy:.2f}%\n")
    f.write(f"  2. Random Forest        : {rf_accuracy:.2f}%\n")
    f.write(f"  3. Support Vector Machine: {svm_accuracy:.2f}%\n\n")
    f.write(f"Best Model: {best_model} ({best_accuracy:.2f}%)\n\n")
    for name, pred in zip(model_names, predictions):
        f.write(f"\n{name} - Classification Report:\n")
        f.write(classification_report(y_test, pred, target_names=['Malignant', 'Benign']))
    f.write("\n\nCharts generated: 10 (see output_charts folder)\n")

print("\nResults saved to: output_charts/results_summary.txt")

# Automatically open the output_charts folder so you can see all images
import subprocess
subprocess.Popen(f'explorer "{os.path.abspath(output_dir)}"')
