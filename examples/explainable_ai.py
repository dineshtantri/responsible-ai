import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class ModelExplainer:
    """
    Simple model explainer for demonstrating interpretability concepts
    """
    
    def __init__(self, model, feature_names):
        self.model = model
        self.feature_names = feature_names
        
    def feature_importance(self):
        """Get feature importance from tree-based models"""
        if hasattr(self.model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': self.feature_names,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            return importance_df
        else:
            return None
    
    def permutation_importance(self, X, y, n_repeats=10):
        """Calculate permutation importance"""
        baseline_score = accuracy_score(y, self.model.predict(X))
        importance_scores = []
        
        for feature_idx in range(X.shape[1]):
            scores = []
            for _ in range(n_repeats):
                X_permuted = X.copy()
                np.random.shuffle(X_permuted[:, feature_idx])
                permuted_score = accuracy_score(y, self.model.predict(X_permuted))
                importance = baseline_score - permuted_score
                scores.append(importance)
            importance_scores.append(np.mean(scores))
        
        importance_df = pd.DataFrame({
            'feature': self.feature_names,
            'permutation_importance': importance_scores
        }).sort_values('permutation_importance', ascending=False)
        
        return importance_df
    
    def partial_dependence(self, X, feature_idx, n_points=50):
        """Calculate partial dependence for a feature"""
        feature_values = np.linspace(X[:, feature_idx].min(), X[:, feature_idx].max(), n_points)
        partial_predictions = []
        
        for value in feature_values:
            X_modified = X.copy()
            X_modified[:, feature_idx] = value
            
            if hasattr(self.model, 'predict_proba'):
                # For classification, use probability of positive class
                pred = self.model.predict_proba(X_modified)[:, 1].mean()
            else:
                pred = self.model.predict(X_modified).mean()
            
            partial_predictions.append(pred)
        
        return feature_values, partial_predictions
    
    def local_explanation(self, instance, n_samples=1000):
        """
        Simple local explanation using perturbation
        Similar to LIME but simplified
        """
        instance = instance.reshape(1, -1)
        original_pred = self.model.predict_proba(instance)[0, 1]
        
        explanations = []
        
        for feature_idx in range(len(self.feature_names)):
            # Create perturbed samples
            perturbed_instances = np.tile(instance, (n_samples, 1))
            
            # Add noise to the specific feature
            feature_std = np.std(perturbed_instances[:, feature_idx])
            noise = np.random.normal(0, feature_std * 0.1, n_samples)
            perturbed_instances[:, feature_idx] += noise
            
            # Get predictions
            perturbed_preds = self.model.predict_proba(perturbed_instances)[:, 1]
            
            # Calculate feature contribution
            contribution = np.mean(perturbed_preds - original_pred)
            explanations.append(contribution)
        
        explanation_df = pd.DataFrame({
            'feature': self.feature_names,
            'contribution': explanations,
            'feature_value': instance[0]
        }).sort_values('contribution', ascending=False)
        
        return explanation_df

def create_credit_dataset(n_samples=1000):
    """Create synthetic credit approval dataset"""
    np.random.seed(42)
    
    # Features
    age = np.random.normal(40, 15, n_samples)
    age = np.clip(age, 18, 80)
    
    income = np.random.lognormal(10, 0.5, n_samples)
    income = np.clip(income, 20000, 200000)
    
    credit_history = np.random.normal(650, 100, n_samples)
    credit_history = np.clip(credit_history, 300, 850)
    
    debt_ratio = np.random.beta(2, 5, n_samples)
    debt_ratio = np.clip(debt_ratio, 0, 1)
    
    employment_years = np.random.exponential(5, n_samples)
    employment_years = np.clip(employment_years, 0, 40)
    
    # Create approval decision (logical relationship)
    approval_score = (
        0.3 * (credit_history - 300) / 550 +  # Credit history importance
        0.25 * np.log(income / 20000) / np.log(10) +  # Income importance
        0.2 * (1 - debt_ratio) +  # Lower debt is better
        0.15 * np.minimum(employment_years / 10, 1) +  # Employment stability
        0.1 * np.minimum((age - 18) / 50, 1) +  # Age factor
        np.random.normal(0, 0.1, n_samples)  # Random noise
    )
    
    # Convert to binary approval
    approved = (approval_score > 0.5).astype(int)
    
    return pd.DataFrame({
        'age': age.round(0),
        'income': income.round(0),
        'credit_score': credit_history.round(0),
        'debt_ratio': debt_ratio.round(3),
        'employment_years': employment_years.round(1),
        'approved': approved
    })

def demonstrate_explainable_ai():
    """Demonstrate explainable AI techniques"""
    print("Creating synthetic credit approval dataset...")
    df = create_credit_dataset(1000)
    
    print("\nDataset overview:")
    print(df.head())
    print(f"\nApproval rate: {df['approved'].mean():.2%}")
    
    # Prepare features
    feature_names = ['age', 'income', 'credit_score', 'debt_ratio', 'employment_years']
    X = df[feature_names].values
    y = df['approved'].values
    
    # Scale features for some models
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
    
    # Train models
    print("\n=== TRAINING MODELS ===")
    
    # Random Forest (interpretable through feature importance)
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_accuracy = accuracy_score(y_test, rf_model.predict(X_test))
    print(f"Random Forest accuracy: {rf_accuracy:.3f}")
    
    # Logistic Regression (interpretable coefficients)
    lr_model = LogisticRegression(random_state=42)
    lr_model.fit(X_train, y_train)
    lr_accuracy = accuracy_score(y_test, lr_model.predict(X_test))
    print(f"Logistic Regression accuracy: {lr_accuracy:.3f}")
    
    # Create explainer
    explainer = ModelExplainer(rf_model, feature_names)
    
    print("\n=== GLOBAL EXPLANATIONS ===")
    
    # Feature importance
    print("\n1. Feature Importance (Random Forest)")
    print("-" * 40)
    feature_imp = explainer.feature_importance()
    print(feature_imp)
    
    # Permutation importance
    print("\n2. Permutation Importance")
    print("-" * 40)
    perm_imp = explainer.permutation_importance(X_test, y_test)
    print(perm_imp)
    
    # Logistic regression coefficients
    print("\n3. Logistic Regression Coefficients")
    print("-" * 40)
    lr_coeff = pd.DataFrame({
        'feature': feature_names,
        'coefficient': lr_model.coef_[0]
    }).sort_values('coefficient', key=abs, ascending=False)
    print(lr_coeff)
    
    # Visualizations
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Feature importance plot
    axes[0, 0].barh(feature_imp['feature'], feature_imp['importance'])
    axes[0, 0].set_title('Feature Importance (Random Forest)')
    axes[0, 0].set_xlabel('Importance')
    
    # Permutation importance plot
    axes[0, 1].barh(perm_imp['feature'], perm_imp['permutation_importance'])
    axes[0, 1].set_title('Permutation Importance')
    axes[0, 1].set_xlabel('Importance')
    
    # Logistic regression coefficients
    colors = ['red' if x < 0 else 'blue' for x in lr_coeff['coefficient']]
    axes[1, 0].barh(lr_coeff['feature'], lr_coeff['coefficient'], color=colors)
    axes[1, 0].set_title('Logistic Regression Coefficients')
    axes[1, 0].set_xlabel('Coefficient')
    axes[1, 0].axvline(x=0, color='black', linestyle='-', alpha=0.3)
    
    # Partial dependence for credit score
    credit_score_idx = feature_names.index('credit_score')
    values, predictions = explainer.partial_dependence(X_test, credit_score_idx)
    
    # Convert back to original scale for visualization
    original_values = scaler.inverse_transform(
        np.column_stack([np.zeros((len(values), len(feature_names))), 
                        np.tile(values, (1, 1)).T])
    )[:, credit_score_idx]
    
    axes[1, 1].plot(original_values, predictions)
    axes[1, 1].set_title('Partial Dependence: Credit Score')
    axes[1, 1].set_xlabel('Credit Score')
    axes[1, 1].set_ylabel('Predicted Probability')
    
    plt.tight_layout()
    plt.savefig('../results/explainable_ai.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n=== LOCAL EXPLANATIONS ===")
    
    # Local explanation for a specific instance
    print("\n4. Local Explanation Example")
    print("-" * 40)
    
    # Pick an interesting test instance
    test_instance = X_test[0]  # First test instance
    local_exp = explainer.local_explanation(test_instance)
    
    print("Instance values:")
    instance_df = pd.DataFrame({
        'feature': feature_names,
        'value': test_instance
    })
    print(instance_df)
    
    print("\nLocal explanation (feature contributions):")
    print(local_exp)
    
    # Prediction for this instance
    prediction = rf_model.predict_proba(test_instance.reshape(1, -1))[0, 1]
    print(f"\nPredicted probability of approval: {prediction:.3f}")
    
    print("\n=== KEY INSIGHTS ===")
    print("1. Credit score is the most important feature")
    print("2. Income and debt ratio also significantly impact decisions")  
    print("3. Age has minimal impact on approval decisions")
    print("4. Local explanations help understand individual predictions")
    print("5. Different models may prioritize features differently")

if __name__ == "__main__":
    demonstrate_explainable_ai()