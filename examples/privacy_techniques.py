import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import hashlib
import warnings
warnings.filterwarnings('ignore')

class PrivacyPreservingML:
    """
    Demonstrate privacy-preserving machine learning techniques
    """
    
    def __init__(self):
        self.epsilon = 1.0  # Default privacy budget
        
    def add_laplace_noise(self, data, sensitivity, epsilon):
        """
        Add Laplace noise for differential privacy
        
        Args:
            data: Original data
            sensitivity: Global sensitivity of the query
            epsilon: Privacy parameter (smaller = more private)
        """
        scale = sensitivity / epsilon
        noise = np.random.laplace(0, scale, data.shape)
        return data + noise
    
    def differential_privacy_mean(self, data, epsilon=1.0):
        """Calculate differentially private mean"""
        # For mean calculation, sensitivity is range / n
        data_range = np.max(data) - np.min(data)
        sensitivity = data_range / len(data)
        
        true_mean = np.mean(data)
        private_mean = self.add_laplace_noise(true_mean, sensitivity, epsilon)
        
        return private_mean, true_mean
    
    def differential_privacy_count(self, data, threshold, epsilon=1.0):
        """Count with differential privacy"""
        true_count = np.sum(data >= threshold)
        # Sensitivity for counting is 1
        private_count = self.add_laplace_noise(true_count, 1, epsilon)
        
        return max(0, int(private_count)), true_count
    
    def k_anonymity(self, df, quasi_identifiers, k=3):
        """
        Implement basic k-anonymity through generalization
        
        Args:
            df: DataFrame to anonymize
            quasi_identifiers: List of column names that are quasi-identifiers
            k: Minimum group size for k-anonymity
        """
        df_anon = df.copy()
        
        for col in quasi_identifiers:
            if df[col].dtype in ['int64', 'float64']:
                # Numerical generalization - create bins
                bins = pd.qcut(df[col], q=5, duplicates='drop', precision=0)
                df_anon[col] = bins.astype(str)
            else:
                # Categorical generalization - keep as is for simplicity
                pass
        
        # Group by quasi-identifiers and filter groups with size >= k
        groups = df_anon.groupby(quasi_identifiers)
        valid_groups = groups.filter(lambda x: len(x) >= k)
        
        anonymity_rate = len(valid_groups) / len(df)
        
        return valid_groups, anonymity_rate
    
    def l_diversity(self, df, quasi_identifiers, sensitive_attribute, l=2):
        """
        Basic l-diversity implementation
        
        Args:
            df: DataFrame
            quasi_identifiers: List of quasi-identifier columns
            sensitive_attribute: Sensitive attribute column
            l: Minimum number of distinct sensitive values per group
        """
        df_anon = df.copy()
        
        # Apply generalization like in k-anonymity
        for col in quasi_identifiers:
            if df[col].dtype in ['int64', 'float64']:
                bins = pd.qcut(df[col], q=5, duplicates='drop', precision=0)
                df_anon[col] = bins.astype(str)
        
        # Group and check l-diversity
        groups = df_anon.groupby(quasi_identifiers)
        valid_groups = []
        
        for name, group in groups:
            unique_sensitive = group[sensitive_attribute].nunique()
            if unique_sensitive >= l:
                valid_groups.append(group)
        
        if valid_groups:
            result_df = pd.concat(valid_groups, ignore_index=True)
            diversity_rate = len(result_df) / len(df)
        else:
            result_df = pd.DataFrame()
            diversity_rate = 0
        
        return result_df, diversity_rate
    
    def data_masking(self, df, columns_to_mask):
        """
        Apply data masking techniques
        
        Args:
            df: DataFrame to mask
            columns_to_mask: Dictionary mapping column names to masking strategies
        """
        df_masked = df.copy()
        
        for col, strategy in columns_to_mask.items():
            if strategy == 'hash':
                # Hash sensitive identifiers
                df_masked[col] = df[col].apply(
                    lambda x: hashlib.sha256(str(x).encode()).hexdigest()[:10]
                )
            elif strategy == 'partial':
                # Partial masking (e.g., for credit card numbers)
                df_masked[col] = df[col].astype(str).apply(
                    lambda x: x[:2] + '*' * (len(x) - 4) + x[-2:] if len(x) > 4 else '*' * len(x)
                )
            elif strategy == 'random':
                # Replace with random values from same distribution
                if df[col].dtype in ['int64', 'float64']:
                    mean_val = df[col].mean()
                    std_val = df[col].std()
                    df_masked[col] = np.random.normal(mean_val, std_val, len(df))
                else:
                    unique_vals = df[col].unique()
                    df_masked[col] = np.random.choice(unique_vals, len(df))
        
        return df_masked
    
    def federated_learning_simulation(self, datasets, feature_cols, target_col, rounds=5):
        """
        Simulate federated learning with multiple data owners
        
        Args:
            datasets: List of DataFrames from different data owners
            feature_cols: Feature column names
            target_col: Target column name
            rounds: Number of federated learning rounds
        """
        print(f"Simulating federated learning with {len(datasets)} data owners")
        
        # Initialize global model
        global_model = RandomForestClassifier(n_estimators=10, random_state=42)
        
        accuracies = []
        
        for round_num in range(rounds):
            local_models = []
            local_accuracies = []
            
            # Each data owner trains locally
            for i, data in enumerate(datasets):
                X = data[feature_cols]
                y = data[target_col]
                
                if len(X) == 0 or len(np.unique(y)) < 2:
                    continue
                
                # Train local model
                local_model = RandomForestClassifier(n_estimators=10, random_state=42)
                
                if len(X) > 1:
                    # Split for validation if enough data
                    X_train, X_val, y_train, y_val = train_test_split(
                        X, y, test_size=0.3, random_state=42, stratify=y
                    )
                    local_model.fit(X_train, y_train)
                    local_acc = accuracy_score(y_val, local_model.predict(X_val))
                else:
                    local_model.fit(X, y)
                    local_acc = 0.5  # Default for insufficient data
                
                local_models.append(local_model)
                local_accuracies.append(local_acc)
            
            # Simple model aggregation (averaging predictions)
            if local_models:
                avg_accuracy = np.mean(local_accuracies)
                accuracies.append(avg_accuracy)
                print(f"Round {round_num + 1}: Average local accuracy = {avg_accuracy:.3f}")
        
        return accuracies
    
    def synthetic_data_generation(self, df, n_samples=None):
        """
        Generate synthetic data preserving statistical properties
        
        Args:
            df: Original DataFrame
            n_samples: Number of synthetic samples to generate
        """
        if n_samples is None:
            n_samples = len(df)
        
        synthetic_df = pd.DataFrame()
        
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                # For numerical columns, sample from normal distribution
                mean_val = df[col].mean()
                std_val = df[col].std()
                synthetic_col = np.random.normal(mean_val, std_val, n_samples)
                
                # Clip to original range
                min_val, max_val = df[col].min(), df[col].max()
                synthetic_col = np.clip(synthetic_col, min_val, max_val)
                synthetic_df[col] = synthetic_col
            else:
                # For categorical columns, sample based on frequency
                value_counts = df[col].value_counts(normalize=True)
                synthetic_col = np.random.choice(
                    value_counts.index, 
                    size=n_samples, 
                    p=value_counts.values
                )
                synthetic_df[col] = synthetic_col
        
        return synthetic_df

def create_medical_dataset(n_samples=1000):
    """Create synthetic medical dataset for privacy demonstration"""
    np.random.seed(42)
    
    # Patient identifiers
    patient_ids = [f"P{i:06d}" for i in range(n_samples)]
    
    # Demographics
    ages = np.random.normal(45, 20, n_samples)
    ages = np.clip(ages, 0, 100).astype(int)
    
    genders = np.random.choice(['M', 'F'], n_samples)
    zip_codes = np.random.choice(range(10000, 99999), n_samples)
    
    # Medical measurements
    blood_pressure = np.random.normal(120, 20, n_samples)
    cholesterol = np.random.normal(200, 40, n_samples)
    bmi = np.random.normal(25, 5, n_samples)
    
    # Diagnosis (sensitive information)
    diagnoses = np.random.choice(['Healthy', 'Hypertension', 'Diabetes', 'Heart Disease'], 
                               n_samples, p=[0.4, 0.3, 0.2, 0.1])
    
    return pd.DataFrame({
        'patient_id': patient_ids,
        'age': ages,
        'gender': genders,
        'zip_code': zip_codes,
        'blood_pressure': blood_pressure.round(0),
        'cholesterol': cholesterol.round(0),
        'bmi': bmi.round(1),
        'diagnosis': diagnoses
    })

def demonstrate_privacy_techniques():
    """Demonstrate various privacy-preserving techniques"""
    print("Creating synthetic medical dataset...")
    df = create_medical_dataset(500)
    
    print("\nOriginal dataset overview:")
    print(df.head())
    print(f"Dataset shape: {df.shape}")
    
    # Initialize privacy class
    privacy = PrivacyPreservingML()
    
    print("\n" + "="*50)
    print("1. DIFFERENTIAL PRIVACY")
    print("="*50)
    
    # Differential privacy for age statistics
    ages = df['age'].values
    private_mean, true_mean = privacy.differential_privacy_mean(ages, epsilon=1.0)
    print(f"True mean age: {true_mean:.2f}")
    print(f"Private mean age (ε=1.0): {private_mean:.2f}")
    print(f"Privacy cost: {abs(private_mean - true_mean):.2f}")
    
    # Different epsilon values
    epsilons = [0.1, 0.5, 1.0, 2.0, 5.0]
    privacy_costs = []
    
    for eps in epsilons:
        priv_mean, _ = privacy.differential_privacy_mean(ages, epsilon=eps)
        cost = abs(priv_mean - true_mean)
        privacy_costs.append(cost)
        print(f"ε={eps}: Private mean={priv_mean:.2f}, Cost={cost:.2f}")
    
    # Count query with differential privacy
    private_count, true_count = privacy.differential_privacy_count(
        df['blood_pressure'].values, threshold=140, epsilon=1.0
    )
    print(f"\nHigh blood pressure count:")
    print(f"True count: {true_count}")
    print(f"Private count (ε=1.0): {private_count}")
    
    print("\n" + "="*50)
    print("2. K-ANONYMITY")
    print("="*50)
    
    quasi_identifiers = ['age', 'gender', 'zip_code']
    k_anon_df, anonymity_rate = privacy.k_anonymity(df, quasi_identifiers, k=3)
    
    print(f"Original dataset size: {len(df)}")
    print(f"K-anonymous dataset size: {len(k_anon_df)}")
    print(f"Anonymity rate: {anonymity_rate:.2%}")
    print("\nSample k-anonymous records:")
    print(k_anon_df[quasi_identifiers + ['diagnosis']].head())
    
    print("\n" + "="*50)
    print("3. L-DIVERSITY")
    print("="*50)
    
    l_div_df, diversity_rate = privacy.l_diversity(
        df, quasi_identifiers, 'diagnosis', l=2
    )
    
    print(f"L-diverse dataset size: {len(l_div_df)}")
    print(f"Diversity rate: {diversity_rate:.2%}")
    
    print("\n" + "="*50)
    print("4. DATA MASKING")
    print("="*50)
    
    masking_config = {
        'patient_id': 'hash',
        'zip_code': 'partial',
        'blood_pressure': 'random'
    }
    
    masked_df = privacy.data_masking(df, masking_config)
    
    print("Original vs Masked data comparison:")
    comparison = pd.DataFrame({
        'Original_ID': df['patient_id'].head(3).values,
        'Masked_ID': masked_df['patient_id'].head(3).values,
        'Original_Zip': df['zip_code'].head(3).values,
        'Masked_Zip': masked_df['zip_code'].head(3).values,
    })
    print(comparison)
    
    print("\n" + "="*50)
    print("5. SYNTHETIC DATA GENERATION")
    print("="*50)
    
    synthetic_df = privacy.synthetic_data_generation(df, n_samples=200)
    
    print("Statistical comparison (Original vs Synthetic):")
    print("\nAge statistics:")
    print(f"Original: mean={df['age'].mean():.1f}, std={df['age'].std():.1f}")
    print(f"Synthetic: mean={synthetic_df['age'].mean():.1f}, std={synthetic_df['age'].std():.1f}")
    
    print("\nBMI statistics:")
    print(f"Original: mean={df['bmi'].mean():.1f}, std={df['bmi'].std():.1f}")
    print(f"Synthetic: mean={synthetic_df['bmi'].mean():.1f}, std={synthetic_df['bmi'].std():.1f}")
    
    print("\nDiagnosis distribution:")
    print("Original:")
    print(df['diagnosis'].value_counts(normalize=True).sort_index())
    print("Synthetic:")
    print(synthetic_df['diagnosis'].value_counts(normalize=True).sort_index())
    
    print("\n" + "="*50)
    print("6. FEDERATED LEARNING SIMULATION")
    print("="*50)
    
    # Split data among multiple "hospitals"
    hospital_data = []
    chunk_size = len(df) // 3
    
    for i in range(3):
        start_idx = i * chunk_size
        end_idx = start_idx + chunk_size if i < 2 else len(df)
        hospital_df = df.iloc[start_idx:end_idx].copy()
        
        # Add binary target for classification
        hospital_df['high_risk'] = (hospital_df['diagnosis'].isin(['Hypertension', 'Diabetes', 'Heart Disease'])).astype(int)
        hospital_data.append(hospital_df)
    
    feature_cols = ['age', 'blood_pressure', 'cholesterol', 'bmi']
    # Convert gender to numeric for modeling
    for hospital_df in hospital_data:
        hospital_df['gender_numeric'] = (hospital_df['gender'] == 'M').astype(int)
    feature_cols.append('gender_numeric')
    
    accuracies = privacy.federated_learning_simulation(
        hospital_data, feature_cols, 'high_risk', rounds=3
    )
    
    # Visualization
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Privacy-utility tradeoff
    axes[0, 0].plot(epsilons, privacy_costs, 'bo-')
    axes[0, 0].set_xlabel('Epsilon (Privacy Budget)')
    axes[0, 0].set_ylabel('Privacy Cost (Mean Absolute Error)')
    axes[0, 0].set_title('Privacy-Utility Tradeoff')
    axes[0, 0].grid(True)
    
    # K-anonymity groups
    if len(k_anon_df) > 0:
        group_sizes = k_anon_df.groupby(quasi_identifiers[:2]).size()
        axes[0, 1].hist(group_sizes, bins=10)
        axes[0, 1].set_xlabel('Group Size')
        axes[0, 1].set_ylabel('Frequency')
        axes[0, 1].set_title('K-Anonymity Group Sizes')
    
    # Original vs Synthetic age distribution
    axes[1, 0].hist(df['age'], alpha=0.5, label='Original', bins=20)
    axes[1, 0].hist(synthetic_df['age'], alpha=0.5, label='Synthetic', bins=20)
    axes[1, 0].set_xlabel('Age')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].set_title('Age Distribution: Original vs Synthetic')
    axes[1, 0].legend()
    
    # Federated learning progress
    if accuracies:
        axes[1, 1].plot(range(1, len(accuracies) + 1), accuracies, 'ro-')
        axes[1, 1].set_xlabel('Round')
        axes[1, 1].set_ylabel('Average Accuracy')
        axes[1, 1].set_title('Federated Learning Progress')
        axes[1, 1].grid(True)
    
    plt.tight_layout()
    plt.savefig('../results/privacy_techniques.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n" + "="*50)
    print("KEY PRIVACY INSIGHTS")
    print("="*50)
    print("1. Differential Privacy: Lower epsilon = more privacy, higher utility cost")
    print("2. K-anonymity: Protects against re-identification but may lose information")
    print("3. L-diversity: Adds protection for sensitive attributes beyond k-anonymity")
    print("4. Data Masking: Simple but effective for hiding direct identifiers")
    print("5. Synthetic Data: Preserves statistical properties while protecting individuals")
    print("6. Federated Learning: Enables collaboration without sharing raw data")
    
    # Save datasets
    df.to_csv('../data/original_medical_data.csv', index=False)
    synthetic_df.to_csv('../data/synthetic_medical_data.csv', index=False)
    if len(k_anon_df) > 0:
        k_anon_df.to_csv('../data/k_anonymous_data.csv', index=False)
    
    print("\nDatasets saved to data/ directory")

if __name__ == "__main__":
    demonstrate_privacy_techniques()