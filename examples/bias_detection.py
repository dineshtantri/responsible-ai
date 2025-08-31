import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder

def create_hiring_dataset(n_samples=1000):
    """Create a synthetic hiring dataset with potential bias"""
    np.random.seed(42)
    
    # Generate features
    age = np.random.normal(35, 10, n_samples)
    age = np.clip(age, 22, 65)
    
    gender = np.random.choice(['Male', 'Female'], n_samples, p=[0.6, 0.4])
    race = np.random.choice(['White', 'Black', 'Hispanic', 'Asian'], n_samples, 
                           p=[0.6, 0.15, 0.15, 0.1])
    
    # Education level (1-5 scale)
    education = np.random.randint(1, 6, n_samples)
    
    # Years of experience
    experience = np.random.exponential(5, n_samples)
    experience = np.clip(experience, 0, 25)
    
    # Technical skills score (biased based on demographics)
    base_skill = np.random.normal(70, 15, n_samples)
    
    # Introduce bias: systematic differences by gender and race
    gender_bias = np.where(gender == 'Male', 5, -5)  # Male advantage
    race_bias = np.where(race == 'White', 3, 
                np.where(race == 'Asian', 2,
                np.where(race == 'Hispanic', -2, -3)))  # White/Asian advantage
    
    technical_skills = base_skill + gender_bias + race_bias
    technical_skills = np.clip(technical_skills, 0, 100)
    
    # Create hiring decision (biased)
    # Should be based primarily on skills, education, and experience
    hire_probability = (
        0.4 * (technical_skills / 100) +
        0.2 * (education / 5) +
        0.2 * (experience / 25) +
        0.1 * (gender_bias / 10) +  # Unfair bias
        0.1 * (race_bias / 10) +    # Unfair bias
        np.random.normal(0, 0.1, n_samples)
    )
    
    hired = (hire_probability > 0.5).astype(int)
    
    return pd.DataFrame({
        'age': age.round(0),
        'gender': gender,
        'race': race,
        'education': education,
        'experience': experience.round(1),
        'technical_skills': technical_skills.round(1),
        'hired': hired
    })

def analyze_bias(df):
    """Analyze bias in hiring decisions"""
    print("=== BIAS ANALYSIS ===\n")
    
    # Overall hiring rates
    overall_rate = df['hired'].mean()
    print(f"Overall hiring rate: {overall_rate:.2%}\n")
    
    # Hiring rates by gender
    print("Hiring rates by gender:")
    gender_rates = df.groupby('gender')['hired'].agg(['mean', 'count'])
    print(gender_rates)
    print()
    
    # Hiring rates by race
    print("Hiring rates by race:")
    race_rates = df.groupby('race')['hired'].agg(['mean', 'count'])
    print(race_rates)
    print()
    
    # Statistical significance tests
    from scipy.stats import chi2_contingency
    
    # Gender bias test
    gender_contingency = pd.crosstab(df['gender'], df['hired'])
    chi2_gender, p_gender = chi2_contingency(gender_contingency)[:2]
    print(f"Gender bias chi-square test p-value: {p_gender:.4f}")
    
    # Race bias test
    race_contingency = pd.crosstab(df['race'], df['hired'])
    chi2_race, p_race = chi2_contingency(race_contingency)[:2]
    print(f"Race bias chi-square test p-value: {p_race:.4f}\n")
    
    return gender_rates, race_rates

def visualize_bias(df):
    """Create visualizations to show bias"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Hiring rates by gender
    gender_rates = df.groupby('gender')['hired'].mean()
    axes[0, 0].bar(gender_rates.index, gender_rates.values)
    axes[0, 0].set_title('Hiring Rates by Gender')
    axes[0, 0].set_ylabel('Hiring Rate')
    
    # Hiring rates by race
    race_rates = df.groupby('race')['hired'].mean()
    axes[0, 1].bar(race_rates.index, race_rates.values)
    axes[0, 1].set_title('Hiring Rates by Race')
    axes[0, 1].set_ylabel('Hiring Rate')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Skills distribution by gender and hiring outcome
    sns.boxplot(data=df, x='gender', y='technical_skills', hue='hired', ax=axes[1, 0])
    axes[1, 0].set_title('Technical Skills by Gender and Hiring Outcome')
    
    # Skills distribution by race and hiring outcome
    sns.boxplot(data=df, x='race', y='technical_skills', hue='hired', ax=axes[1, 1])
    axes[1, 1].set_title('Technical Skills by Race and Hiring Outcome')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('../results/bias_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def train_biased_model(df):
    """Train a model that may perpetuate bias"""
    # Prepare features
    le_gender = LabelEncoder()
    le_race = LabelEncoder()
    
    df_encoded = df.copy()
    df_encoded['gender_encoded'] = le_gender.fit_transform(df['gender'])
    df_encoded['race_encoded'] = le_race.fit_transform(df['race'])
    
    features = ['age', 'gender_encoded', 'race_encoded', 'education', 'experience', 'technical_skills']
    X = df_encoded[features]
    y = df_encoded['hired']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model accuracy: {accuracy:.3f}")
    
    # Feature importance
    importance_df = pd.DataFrame({
        'feature': features,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\nFeature importance:")
    print(importance_df)
    
    return model, le_gender, le_race, X_test, y_test, y_pred

def main():
    """Main function to demonstrate bias detection"""
    print("Creating synthetic hiring dataset...")
    df = create_hiring_dataset(1000)
    
    print("\nDataset overview:")
    print(df.head())
    print(f"\nDataset shape: {df.shape}")
    print(f"\nData types:\n{df.dtypes}")
    
    # Analyze bias
    gender_rates, race_rates = analyze_bias(df)
    
    # Create visualizations
    visualize_bias(df)
    
    # Train model
    print("\n=== MODEL TRAINING ===")
    model, le_gender, le_race, X_test, y_test, y_pred = train_biased_model(df)
    
    # Save dataset for further analysis
    df.to_csv('../data/hiring_dataset.csv', index=False)
    print("\nDataset saved to data/hiring_dataset.csv")
    
    print("\n=== KEY FINDINGS ===")
    print("1. The dataset shows clear bias in hiring decisions")
    print("2. Gender and race significantly affect hiring outcomes")
    print("3. The ML model learns and perpetuates these biases")
    print("4. Even with good technical skills, some groups face discrimination")

if __name__ == "__main__":
    main()