import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("RESPONSIBLE AI HANDS-ON DEMONSTRATION")
print("=" * 60)

# 1. BIAS DETECTION EXAMPLE
print("\n1. BIAS DETECTION IN HIRING")
print("-" * 30)

def create_hiring_dataset(n_samples=1000):
    """Create synthetic hiring dataset with bias"""
    np.random.seed(42)
    
    gender = np.random.choice(['Male', 'Female'], n_samples, p=[0.6, 0.4])
    race = np.random.choice(['White', 'Black', 'Hispanic', 'Asian'], n_samples, 
                           p=[0.6, 0.15, 0.15, 0.1])
    
    # Skills with bias
    base_skill = np.random.normal(70, 15, n_samples)
    gender_bias = np.where(gender == 'Male', 5, -5)
    race_bias = np.where(race == 'White', 3, 
                np.where(race == 'Asian', 2,
                np.where(race == 'Hispanic', -2, -3)))
    
    technical_skills = base_skill + gender_bias + race_bias
    technical_skills = np.clip(technical_skills, 0, 100)
    
    # Biased hiring decisions
    hire_probability = (
        0.6 * (technical_skills / 100) +
        0.2 * (gender_bias / 10) +
        0.2 * (race_bias / 10) +
        np.random.normal(0, 0.1, n_samples)
    )
    
    hired = (hire_probability > 0.5).astype(int)
    
    return pd.DataFrame({
        'gender': gender,
        'race': race,
        'technical_skills': technical_skills.round(1),
        'hired': hired
    })

# Create dataset
df = create_hiring_dataset(1000)
print(f"Dataset created: {len(df)} records")
print(f"Overall hiring rate: {df['hired'].mean():.1%}")

# Analyze bias by gender
print("\nBias Analysis by Gender:")
gender_rates = df.groupby('gender')['hired'].agg(['mean', 'count'])
print(gender_rates)

# Analyze bias by race
print("\nBias Analysis by Race:")
race_rates = df.groupby('race')['hired'].agg(['mean', 'count'])
print(race_rates)

# Calculate disparate impact
male_rate = df[df['gender'] == 'Male']['hired'].mean()
female_rate = df[df['gender'] == 'Female']['hired'].mean()
disparate_impact = female_rate / male_rate
print(f"\nDisparate Impact (Female/Male): {disparate_impact:.3f}")
print(f"Passes 80% rule: {'YES' if disparate_impact >= 0.8 else 'NO'}")

# 2. FAIRNESS METRICS
print("\n\n2. FAIRNESS METRICS EVALUATION")
print("-" * 30)

class SimpleFairnessMetrics:
    def __init__(self, y_true, y_pred, sensitive_attr):
        self.y_true = y_true
        self.y_pred = y_pred
        self.sensitive_attr = sensitive_attr
    
    def demographic_parity(self):
        """Calculate positive prediction rate by group"""
        results = {}
        for group in self.sensitive_attr.unique():
            mask = self.sensitive_attr == group
            positive_rate = self.y_pred[mask].mean()
            results[group] = positive_rate
        return results
    
    def equalized_odds(self):
        """Calculate TPR and FPR by group"""
        results = {}
        for group in self.sensitive_attr.unique():
            mask = self.sensitive_attr == group
            group_true = self.y_true[mask]
            group_pred = self.y_pred[mask]
            
            if (group_true == 1).sum() > 0:
                tpr = ((group_true == 1) & (group_pred == 1)).sum() / (group_true == 1).sum()
            else:
                tpr = 0
                
            if (group_true == 0).sum() > 0:
                fpr = ((group_true == 0) & (group_pred == 1)).sum() / (group_true == 0).sum()
            else:
                fpr = 0
            
            results[group] = {'TPR': tpr, 'FPR': fpr}
        return results

# Train a model
le_gender = LabelEncoder()
le_race = LabelEncoder()

df_encoded = df.copy()
df_encoded['gender_encoded'] = le_gender.fit_transform(df['gender'])
df_encoded['race_encoded'] = le_race.fit_transform(df['race'])

X = df_encoded[['gender_encoded', 'race_encoded', 'technical_skills']]
y = df_encoded['hired']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print(f"Model Accuracy: {accuracy_score(y_test, y_pred):.3f}")

# Apply fairness metrics
test_gender = df.iloc[X_test.index]['gender']
fm = SimpleFairnessMetrics(y_test.values, y_pred, test_gender)

print("\nDemographic Parity:")
dp_results = fm.demographic_parity()
for group, rate in dp_results.items():
    print(f"  {group}: {rate:.3f}")

print("\nEqualized Odds:")
eo_results = fm.equalized_odds()
for group, rates in eo_results.items():
    print(f"  {group}: TPR={rates['TPR']:.3f}, FPR={rates['FPR']:.3f}")

# 3. EXPLAINABLE AI EXAMPLE
print("\n\n3. EXPLAINABLE AI")
print("-" * 30)

# Feature importance
feature_names = ['gender', 'race', 'technical_skills']
importance = model.feature_importances_
importance_df = pd.DataFrame({
    'feature': feature_names,
    'importance': importance
}).sort_values('importance', ascending=False)

print("Feature Importance:")
print(importance_df.to_string(index=False))

print(f"\nKey insight: Technical skills account for {importance[2]:.1%} of the model's decisions")

# 4. PRIVACY TECHNIQUES
print("\n\n4. PRIVACY-PRESERVING TECHNIQUES")
print("-" * 30)

def add_laplace_noise(data, sensitivity, epsilon):
    """Add Laplace noise for differential privacy"""
    scale = sensitivity / epsilon
    noise = np.random.laplace(0, scale, data.shape)
    return data + noise

# Demonstrate differential privacy
ages = np.random.normal(35, 10, 1000)
true_mean = np.mean(ages)

# Different privacy levels
epsilons = [0.1, 1.0, 10.0]
print("Differential Privacy - Age Mean:")
print(f"True mean: {true_mean:.2f}")

for epsilon in epsilons:
    private_mean = add_laplace_noise(true_mean, 1.0, epsilon)
    privacy_cost = abs(private_mean - true_mean)
    print(f"  epsilon={epsilon}: {private_mean:.2f} (cost: {privacy_cost:.2f})")

# K-anonymity example
print(f"\nK-Anonymity Example:")
print("Original data sample:")
sample_data = df[['gender', 'race', 'technical_skills', 'hired']].head(3)
print(sample_data.to_string(index=False))

print("\nGeneralized (k-anonymous) data:")
df_anon = df.copy()
# Generalize technical skills into bins
df_anon['technical_skills'] = pd.cut(df['technical_skills'], 
                                   bins=[0, 50, 70, 85, 100], 
                                   labels=['Low', 'Medium', 'High', 'Very High'])
sample_anon = df_anon[['gender', 'race', 'technical_skills', 'hired']].head(3)
print(sample_anon.to_string(index=False))

# 5. MODEL TRANSPARENCY
print("\n\n5. MODEL TRANSPARENCY & DOCUMENTATION")
print("-" * 30)

print("Model Card Summary:")
print("  Name: Fair Hiring Decision Model")
print("  Type: Binary Classification")
print("  Algorithm: Random Forest")
print(f"  Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(f"  Gender Disparate Impact: {disparate_impact:.3f}")
print("  Risk Level: High (employment decisions)")
print("  Mitigation: Bias monitoring, human oversight required")

print("\nEthical Considerations:")
print("  [+] Bias detection implemented")
print("  [+] Fairness metrics calculated")
print("  [+] Explainability provided")
print("  [!] Human review required for final decisions")
print("  [!] Regular retraining needed")

# 6. BIAS MITIGATION STRATEGIES
print("\n\n6. BIAS MITIGATION STRATEGIES")
print("-" * 30)

print("Detected Issues:")
print(f"  - Gender bias: {disparate_impact:.3f} (should be >= 0.8)")
print(f"  - Model relies on gender: {importance[0]:.1%} importance")

print("\nMitigation Approaches:")
print("  1. Remove gender from features entirely")
print("  2. Apply fairness constraints during training")
print("  3. Post-processing to equalize outcomes")
print("  4. Collect more balanced training data")
print("  5. Regular bias monitoring in production")

# Demonstrate mitigation: Remove gender feature
print("\nMitigation Example - Remove Gender Feature:")
X_fair = df_encoded[['race_encoded', 'technical_skills']]
X_train_fair, X_test_fair, y_train_fair, y_test_fair = train_test_split(
    X_fair, y, test_size=0.2, random_state=42
)

model_fair = RandomForestClassifier(random_state=42)
model_fair.fit(X_train_fair, y_train_fair)
y_pred_fair = model_fair.predict(X_test_fair)

print(f"Fair model accuracy: {accuracy_score(y_test_fair, y_pred_fair):.3f}")

# Check if bias reduced
test_gender_fair = df.iloc[X_test_fair.index]['gender']
fm_fair = SimpleFairnessMetrics(y_test_fair.values, y_pred_fair, test_gender_fair)
dp_fair = fm_fair.demographic_parity()

male_rate_fair = dp_fair.get('Male', 0)
female_rate_fair = dp_fair.get('Female', 0)
new_disparate_impact = female_rate_fair / male_rate_fair if male_rate_fair > 0 else 0

print(f"New disparate impact: {new_disparate_impact:.3f}")
print(f"Improvement: {'YES' if new_disparate_impact > disparate_impact else 'NO'}")

print("\n" + "=" * 60)
print("RESPONSIBLE AI DEMONSTRATION COMPLETE")
print("=" * 60)

print("\nKey Lessons Learned:")
print("1. Bias Detection: Found significant gender and race bias")
print("2. Fairness Metrics: Multiple metrics reveal different aspects")
print("3. Explainability: Technical skills most important, but bias exists")
print("4. Privacy: Differential privacy trades utility for privacy")
print("5. Transparency: Model cards document risks and mitigations")
print("6. Mitigation: Removing biased features can improve fairness")

print("\nReal-World Applications:")
print("- Hiring: Ensure equal opportunity across demographics")
print("- Lending: Prevent discriminatory credit decisions")
print("- Healthcare: Avoid bias in diagnostic systems")
print("- Criminal Justice: Fair risk assessment tools")
print("- Education: Equitable admissions and grading")

print("\nNext Steps for Your Projects:")
print("1. Identify sensitive attributes in your data")
print("2. Test models across different demographic groups")
print("3. Calculate multiple fairness metrics")
print("4. Implement bias mitigation techniques")
print("5. Create comprehensive model documentation")
print("6. Establish ongoing monitoring processes")

print(f"\nDataset saved to: data/hiring_dataset.csv")
df.to_csv('data/hiring_dataset.csv', index=False)
print("Ready for further analysis!")