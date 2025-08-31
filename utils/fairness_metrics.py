import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

class FairnessMetrics:
    """
    Comprehensive fairness metrics for evaluating AI model bias
    """
    
    def __init__(self, y_true, y_pred, sensitive_features):
        """
        Initialize fairness metrics calculator
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            sensitive_features: DataFrame with sensitive attributes (gender, race, etc.)
        """
        self.y_true = y_true
        self.y_pred = y_pred
        self.sensitive_features = sensitive_features
        self.groups = self._identify_groups()
        
    def _identify_groups(self):
        """Identify unique groups based on sensitive features"""
        if isinstance(self.sensitive_features, pd.Series):
            return self.sensitive_features.unique()
        else:
            # For multiple sensitive attributes, create group combinations
            return self.sensitive_features.drop_duplicates().values.tolist()
    
    def demographic_parity(self):
        """
        Calculate demographic parity (statistical parity)
        Measures if positive prediction rates are equal across groups
        """
        results = {}
        
        if isinstance(self.sensitive_features, pd.Series):
            for group in self.groups:
                mask = self.sensitive_features == group
                positive_rate = self.y_pred[mask].mean()
                results[group] = positive_rate
        else:
            # Handle multiple sensitive features
            for col in self.sensitive_features.columns:
                results[col] = {}
                for group in self.sensitive_features[col].unique():
                    mask = self.sensitive_features[col] == group
                    positive_rate = self.y_pred[mask].mean()
                    results[col][group] = positive_rate
        
        return results
    
    def equalized_odds(self):
        """
        Calculate equalized odds
        Measures if true positive and false positive rates are equal across groups
        """
        results = {}
        
        if isinstance(self.sensitive_features, pd.Series):
            for group in self.groups:
                mask = self.sensitive_features == group
                if mask.sum() == 0:
                    continue
                    
                group_true = self.y_true[mask]
                group_pred = self.y_pred[mask]
                
                # True Positive Rate
                tpr = ((group_true == 1) & (group_pred == 1)).sum() / (group_true == 1).sum() if (group_true == 1).sum() > 0 else 0
                # False Positive Rate  
                fpr = ((group_true == 0) & (group_pred == 1)).sum() / (group_true == 0).sum() if (group_true == 0).sum() > 0 else 0
                
                results[group] = {'TPR': tpr, 'FPR': fpr}
        else:
            for col in self.sensitive_features.columns:
                results[col] = {}
                for group in self.sensitive_features[col].unique():
                    mask = self.sensitive_features[col] == group
                    if mask.sum() == 0:
                        continue
                        
                    group_true = self.y_true[mask]
                    group_pred = self.y_pred[mask]
                    
                    tpr = ((group_true == 1) & (group_pred == 1)).sum() / (group_true == 1).sum() if (group_true == 1).sum() > 0 else 0
                    fpr = ((group_true == 0) & (group_pred == 1)).sum() / (group_true == 0).sum() if (group_true == 0).sum() > 0 else 0
                    
                    results[col][group] = {'TPR': tpr, 'FPR': fpr}
        
        return results
    
    def equality_of_opportunity(self):
        """
        Calculate equality of opportunity
        Measures if true positive rates are equal across groups
        """
        results = {}
        
        if isinstance(self.sensitive_features, pd.Series):
            for group in self.groups:
                mask = self.sensitive_features == group
                if mask.sum() == 0:
                    continue
                    
                group_true = self.y_true[mask]
                group_pred = self.y_pred[mask]
                
                # True Positive Rate for positive class
                tpr = ((group_true == 1) & (group_pred == 1)).sum() / (group_true == 1).sum() if (group_true == 1).sum() > 0 else 0
                results[group] = tpr
        else:
            for col in self.sensitive_features.columns:
                results[col] = {}
                for group in self.sensitive_features[col].unique():
                    mask = self.sensitive_features[col] == group
                    if mask.sum() == 0:
                        continue
                        
                    group_true = self.y_true[mask]
                    group_pred = self.y_pred[mask]
                    
                    tpr = ((group_true == 1) & (group_pred == 1)).sum() / (group_true == 1).sum() if (group_true == 1).sum() > 0 else 0
                    results[col][group] = tpr
        
        return results
    
    def predictive_parity(self):
        """
        Calculate predictive parity (calibration)
        Measures if precision is equal across groups
        """
        results = {}
        
        if isinstance(self.sensitive_features, pd.Series):
            for group in self.groups:
                mask = self.sensitive_features == group
                if mask.sum() == 0:
                    continue
                    
                group_true = self.y_true[mask]
                group_pred = self.y_pred[mask]
                
                # Precision (Positive Predictive Value)
                precision = ((group_true == 1) & (group_pred == 1)).sum() / (group_pred == 1).sum() if (group_pred == 1).sum() > 0 else 0
                results[group] = precision
        else:
            for col in self.sensitive_features.columns:
                results[col] = {}
                for group in self.sensitive_features[col].unique():
                    mask = self.sensitive_features[col] == group
                    if mask.sum() == 0:
                        continue
                        
                    group_true = self.y_true[mask]
                    group_pred = self.y_pred[mask]
                    
                    precision = ((group_true == 1) & (group_pred == 1)).sum() / (group_pred == 1).sum() if (group_pred == 1).sum() > 0 else 0
                    results[col][group] = precision
        
        return results
    
    def calculate_disparate_impact(self, threshold=0.8):
        """
        Calculate disparate impact ratio
        A ratio below 0.8 is often considered evidence of adverse impact
        """
        dp_results = self.demographic_parity()
        disparate_impact = {}
        
        if isinstance(self.sensitive_features, pd.Series):
            rates = list(dp_results.values())
            min_rate = min(rates)
            max_rate = max(rates)
            
            for group, rate in dp_results.items():
                # Calculate ratio of this group's rate to the highest rate
                ratio = rate / max_rate if max_rate > 0 else 0
                disparate_impact[group] = {
                    'ratio': ratio,
                    'passes_threshold': ratio >= threshold
                }
        else:
            for col in dp_results:
                disparate_impact[col] = {}
                rates = list(dp_results[col].values())
                max_rate = max(rates) if rates else 0
                
                for group, rate in dp_results[col].items():
                    ratio = rate / max_rate if max_rate > 0 else 0
                    disparate_impact[col][group] = {
                        'ratio': ratio,
                        'passes_threshold': ratio >= threshold
                    }
        
        return disparate_impact
    
    def generate_fairness_report(self):
        """Generate comprehensive fairness report"""
        print("=" * 50)
        print("FAIRNESS EVALUATION REPORT")
        print("=" * 50)
        
        # Demographic Parity
        print("\n1. DEMOGRAPHIC PARITY")
        print("-" * 20)
        dp_results = self.demographic_parity()
        if isinstance(self.sensitive_features, pd.Series):
            for group, rate in dp_results.items():
                print(f"{group}: {rate:.3f}")
        else:
            for col, groups in dp_results.items():
                print(f"\n{col}:")
                for group, rate in groups.items():
                    print(f"  {group}: {rate:.3f}")
        
        # Disparate Impact
        print("\n2. DISPARATE IMPACT (80% Rule)")
        print("-" * 20)
        di_results = self.calculate_disparate_impact()
        if isinstance(self.sensitive_features, pd.Series):
            for group, metrics in di_results.items():
                status = "PASS" if metrics['passes_threshold'] else "FAIL"
                print(f"{group}: {metrics['ratio']:.3f} ({status})")
        else:
            for col, groups in di_results.items():
                print(f"\n{col}:")
                for group, metrics in groups.items():
                    status = "PASS" if metrics['passes_threshold'] else "FAIL"
                    print(f"  {group}: {metrics['ratio']:.3f} ({status})")
        
        # Equalized Odds
        print("\n3. EQUALIZED ODDS")
        print("-" * 20)
        eo_results = self.equalized_odds()
        if isinstance(self.sensitive_features, pd.Series):
            for group, rates in eo_results.items():
                print(f"{group}: TPR={rates['TPR']:.3f}, FPR={rates['FPR']:.3f}")
        else:
            for col, groups in eo_results.items():
                print(f"\n{col}:")
                for group, rates in groups.items():
                    print(f"  {group}: TPR={rates['TPR']:.3f}, FPR={rates['FPR']:.3f}")
        
        # Equality of Opportunity
        print("\n4. EQUALITY OF OPPORTUNITY")
        print("-" * 20)
        eop_results = self.equality_of_opportunity()
        if isinstance(self.sensitive_features, pd.Series):
            for group, rate in eop_results.items():
                print(f"{group}: {rate:.3f}")
        else:
            for col, groups in eop_results.items():
                print(f"\n{col}:")
                for group, rate in groups.items():
                    print(f"  {group}: {rate:.3f}")
        
        # Predictive Parity
        print("\n5. PREDICTIVE PARITY")
        print("-" * 20)
        pp_results = self.predictive_parity()
        if isinstance(self.sensitive_features, pd.Series):
            for group, rate in pp_results.items():
                print(f"{group}: {rate:.3f}")
        else:
            for col, groups in pp_results.items():
                print(f"\n{col}:")
                for group, rate in groups.items():
                    print(f"  {group}: {rate:.3f}")
    
    def visualize_fairness_metrics(self, save_path=None):
        """Create visualizations for fairness metrics"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Demographic Parity
        dp_results = self.demographic_parity()
        if isinstance(self.sensitive_features, pd.Series):
            groups = list(dp_results.keys())
            values = list(dp_results.values())
            axes[0, 0].bar(groups, values)
            axes[0, 0].set_title('Demographic Parity')
            axes[0, 0].set_ylabel('Positive Prediction Rate')
        else:
            # Handle multiple attributes - show first one
            col = list(dp_results.keys())[0]
            groups = list(dp_results[col].keys())
            values = list(dp_results[col].values())
            axes[0, 0].bar(groups, values)
            axes[0, 0].set_title(f'Demographic Parity - {col}')
            axes[0, 0].set_ylabel('Positive Prediction Rate')
        
        # Disparate Impact
        di_results = self.calculate_disparate_impact()
        if isinstance(self.sensitive_features, pd.Series):
            groups = list(di_results.keys())
            ratios = [di_results[g]['ratio'] for g in groups]
            colors = ['green' if di_results[g]['passes_threshold'] else 'red' for g in groups]
            axes[0, 1].bar(groups, ratios, color=colors)
            axes[0, 1].axhline(y=0.8, color='black', linestyle='--', label='80% Rule')
            axes[0, 1].set_title('Disparate Impact')
            axes[0, 1].set_ylabel('Impact Ratio')
            axes[0, 1].legend()
        
        # Equalized Odds
        eo_results = self.equalized_odds()
        if isinstance(self.sensitive_features, pd.Series):
            groups = list(eo_results.keys())
            tpr_values = [eo_results[g]['TPR'] for g in groups]
            fpr_values = [eo_results[g]['FPR'] for g in groups]
            
            x = np.arange(len(groups))
            width = 0.35
            
            axes[1, 0].bar(x - width/2, tpr_values, width, label='TPR', alpha=0.8)
            axes[1, 0].bar(x + width/2, fpr_values, width, label='FPR', alpha=0.8)
            axes[1, 0].set_xlabel('Groups')
            axes[1, 0].set_ylabel('Rate')
            axes[1, 0].set_title('Equalized Odds')
            axes[1, 0].set_xticks(x)
            axes[1, 0].set_xticklabels(groups)
            axes[1, 0].legend()
        
        # Equality of Opportunity
        eop_results = self.equality_of_opportunity()
        if isinstance(self.sensitive_features, pd.Series):
            groups = list(eop_results.keys())
            values = list(eop_results.values())
            axes[1, 1].bar(groups, values)
            axes[1, 1].set_title('Equality of Opportunity')
            axes[1, 1].set_ylabel('True Positive Rate')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()

def demonstrate_fairness_metrics():
    """Demonstrate fairness metrics with example data"""
    # Create example data
    np.random.seed(42)
    n = 1000
    
    # Sensitive attribute
    gender = np.random.choice(['Male', 'Female'], n, p=[0.6, 0.4])
    
    # True labels (biased toward males)
    y_true = np.random.choice([0, 1], n, p=[0.3, 0.7])
    
    # Predictions (more biased toward males)
    male_mask = gender == 'Male'
    y_pred = y_true.copy()
    
    # Introduce prediction bias - males get more positive predictions
    male_indices = np.where(male_mask)[0]
    female_indices = np.where(~male_mask)[0]
    
    # Flip some female positives to negatives
    female_positives = female_indices[y_true[female_indices] == 1]
    flip_count = int(len(female_positives) * 0.2)
    if flip_count > 0:
        flip_indices = np.random.choice(female_positives, flip_count, replace=False)
        y_pred[flip_indices] = 0
    
    # Create fairness metrics instance
    fm = FairnessMetrics(y_true, y_pred, pd.Series(gender, name='gender'))
    
    # Generate report
    fm.generate_fairness_report()
    
    # Create visualizations
    fm.visualize_fairness_metrics('../results/fairness_metrics.png')

if __name__ == "__main__":
    demonstrate_fairness_metrics()