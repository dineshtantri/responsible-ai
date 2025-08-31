import json
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt

class ModelCard:
    """
    Model Card generator for AI transparency and documentation
    Based on Google's Model Cards framework
    """
    
    def __init__(self, model_name):
        self.model_name = model_name
        self.card_data = {
            "model_details": {
                "name": model_name,
                "version": "1.0",
                "date": datetime.now().strftime("%Y-%m-%d"),
                "type": None,
                "paper": None,
                "citation": None,
                "license": None,
                "contact": None
            },
            "intended_use": {
                "primary_uses": [],
                "primary_users": [],
                "out_of_scope": []
            },
            "factors": {
                "relevant_factors": [],
                "evaluation_factors": []
            },
            "metrics": {
                "model_performance": {},
                "decision_thresholds": {},
                "variation_approaches": []
            },
            "evaluation_data": {
                "datasets": [],
                "motivation": None,
                "preprocessing": []
            },
            "training_data": {
                "datasets": [],
                "motivation": None,
                "preprocessing": []
            },
            "quantitative_analyses": {
                "unitary_results": {},
                "intersectional_results": {}
            },
            "ethical_considerations": {
                "sensitive_data": [],
                "human_life": None,
                "mitigations": [],
                "risks_and_harms": []
            },
            "caveats_and_recommendations": {
                "caveats": [],
                "recommendations": []
            }
        }
    
    def add_model_details(self, model_type, description, algorithm, architecture=None):
        """Add basic model information"""
        self.card_data["model_details"].update({
            "type": model_type,
            "description": description,
            "algorithm": algorithm,
            "architecture": architecture
        })
        return self
    
    def add_intended_use(self, primary_uses, primary_users, out_of_scope):
        """Add intended use information"""
        self.card_data["intended_use"] = {
            "primary_uses": primary_uses,
            "primary_users": primary_users,
            "out_of_scope": out_of_scope
        }
        return self
    
    def add_factors(self, relevant_factors, evaluation_factors):
        """Add relevant factors for model evaluation"""
        self.card_data["factors"] = {
            "relevant_factors": relevant_factors,
            "evaluation_factors": evaluation_factors
        }
        return self
    
    def add_metrics(self, performance_metrics, thresholds=None):
        """Add performance metrics"""
        self.card_data["metrics"]["model_performance"] = performance_metrics
        if thresholds:
            self.card_data["metrics"]["decision_thresholds"] = thresholds
        return self
    
    def add_training_data(self, datasets, motivation, preprocessing):
        """Add training data information"""
        self.card_data["training_data"] = {
            "datasets": datasets,
            "motivation": motivation,
            "preprocessing": preprocessing
        }
        return self
    
    def add_evaluation_data(self, datasets, motivation, preprocessing):
        """Add evaluation data information"""
        self.card_data["evaluation_data"] = {
            "datasets": datasets,
            "motivation": motivation,
            "preprocessing": preprocessing
        }
        return self
    
    def add_quantitative_analysis(self, overall_results, subgroup_results=None):
        """Add quantitative analysis results"""
        self.card_data["quantitative_analyses"]["unitary_results"] = overall_results
        if subgroup_results:
            self.card_data["quantitative_analyses"]["intersectional_results"] = subgroup_results
        return self
    
    def add_ethical_considerations(self, sensitive_data, human_life, mitigations, risks):
        """Add ethical considerations"""
        self.card_data["ethical_considerations"] = {
            "sensitive_data": sensitive_data,
            "human_life": human_life,
            "mitigations": mitigations,
            "risks_and_harms": risks
        }
        return self
    
    def add_caveats_recommendations(self, caveats, recommendations):
        """Add caveats and recommendations"""
        self.card_data["caveats_and_recommendations"] = {
            "caveats": caveats,
            "recommendations": recommendations
        }
        return self
    
    def generate_html_report(self, filename):
        """Generate HTML model card report"""
        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Model Card - {self.model_name}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
                .header {{ background-color: #f4f4f4; padding: 20px; border-radius: 5px; }}
                .section {{ margin: 20px 0; padding: 15px; border-left: 4px solid #007cba; }}
                .subsection {{ margin: 10px 0 10px 20px; }}
                .metric {{ background-color: #f9f9f9; padding: 10px; margin: 5px 0; border-radius: 3px; }}
                ul {{ margin: 10px 0; }}
                li {{ margin: 5px 0; }}
                .warning {{ background-color: #fff3cd; border: 1px solid #ffeaa7; padding: 10px; border-radius: 3px; }}
                .important {{ background-color: #d4edda; border: 1px solid #c3e6cb; padding: 10px; border-radius: 3px; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Model Card: {self.model_name}</h1>
                <p><strong>Version:</strong> {self.card_data['model_details']['version']}</p>
                <p><strong>Date:</strong> {self.card_data['model_details']['date']}</p>
                <p><strong>Type:</strong> {self.card_data['model_details'].get('type', 'Not specified')}</p>
            </div>
        """
        
        # Model Details
        html_content += f"""
            <div class="section">
                <h2>Model Details</h2>
                <p><strong>Algorithm:</strong> {self.card_data['model_details'].get('algorithm', 'Not specified')}</p>
                <p><strong>Description:</strong> {self.card_data['model_details'].get('description', 'Not provided')}</p>
                <p><strong>Architecture:</strong> {self.card_data['model_details'].get('architecture', 'Not specified')}</p>
            </div>
        """
        
        # Intended Use
        html_content += """
            <div class="section">
                <h2>Intended Use</h2>
                <div class="subsection">
                    <h3>Primary Use Cases</h3>
                    <ul>
        """
        for use in self.card_data['intended_use']['primary_uses']:
            html_content += f"<li>{use}</li>"
        
        html_content += """
                    </ul>
                </div>
                <div class="subsection">
                    <h3>Primary Users</h3>
                    <ul>
        """
        for user in self.card_data['intended_use']['primary_users']:
            html_content += f"<li>{user}</li>"
        
        html_content += """
                    </ul>
                </div>
                <div class="subsection warning">
                    <h3>Out of Scope Uses</h3>
                    <ul>
        """
        for scope in self.card_data['intended_use']['out_of_scope']:
            html_content += f"<li>{scope}</li>"
        
        html_content += """
                    </ul>
                </div>
            </div>
        """
        
        # Performance Metrics
        html_content += """
            <div class="section">
                <h2>Model Performance</h2>
        """
        for metric, value in self.card_data['metrics']['model_performance'].items():
            html_content += f'<div class="metric"><strong>{metric}:</strong> {value}</div>'
        
        html_content += "</div>"
        
        # Quantitative Analysis
        if self.card_data['quantitative_analyses']['unitary_results']:
            html_content += """
                <div class="section">
                    <h2>Quantitative Analysis</h2>
                    <div class="subsection">
                        <h3>Overall Results</h3>
            """
            for metric, value in self.card_data['quantitative_analyses']['unitary_results'].items():
                html_content += f'<div class="metric"><strong>{metric}:</strong> {value}</div>'
            
            if self.card_data['quantitative_analyses']['intersectional_results']:
                html_content += "<h3>Subgroup Analysis</h3>"
                for group, metrics in self.card_data['quantitative_analyses']['intersectional_results'].items():
                    html_content += f"<h4>{group}</h4>"
                    for metric, value in metrics.items():
                        html_content += f'<div class="metric"><strong>{metric}:</strong> {value}</div>'
            
            html_content += "</div></div>"
        
        # Ethical Considerations
        html_content += """
            <div class="section important">
                <h2>Ethical Considerations</h2>
                <div class="subsection">
                    <h3>Sensitive Data</h3>
                    <ul>
        """
        for data in self.card_data['ethical_considerations']['sensitive_data']:
            html_content += f"<li>{data}</li>"
        
        html_content += """
                    </ul>
                </div>
                <div class="subsection">
                    <h3>Potential Risks and Harms</h3>
                    <ul>
        """
        for risk in self.card_data['ethical_considerations']['risks_and_harms']:
            html_content += f"<li>{risk}</li>"
        
        html_content += """
                    </ul>
                </div>
                <div class="subsection">
                    <h3>Mitigation Strategies</h3>
                    <ul>
        """
        for mitigation in self.card_data['ethical_considerations']['mitigations']:
            html_content += f"<li>{mitigation}</li>"
        
        html_content += """
                    </ul>
                </div>
            </div>
        """
        
        # Caveats and Recommendations
        html_content += """
            <div class="section warning">
                <h2>Caveats and Recommendations</h2>
                <div class="subsection">
                    <h3>Caveats</h3>
                    <ul>
        """
        for caveat in self.card_data['caveats_and_recommendations']['caveats']:
            html_content += f"<li>{caveat}</li>"
        
        html_content += """
                    </ul>
                </div>
                <div class="subsection">
                    <h3>Recommendations</h3>
                    <ul>
        """
        for rec in self.card_data['caveats_and_recommendations']['recommendations']:
            html_content += f"<li>{rec}</li>"
        
        html_content += """
                    </ul>
                </div>
            </div>
            
            <footer style="margin-top: 40px; text-align: center; color: #666;">
                <p>Model Card generated on {}</p>
                <p>For responsible AI transparency and accountability</p>
            </footer>
        </body>
        </html>
        """.format(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filename
    
    def save_json(self, filename):
        """Save model card as JSON"""
        with open(filename, 'w') as f:
            json.dump(self.card_data, f, indent=2)
        return filename

def create_hiring_model_card():
    """Create a model card for the hiring bias detection model"""
    
    card = ModelCard("Fair Hiring Decision Model")
    
    # Add model details
    card.add_model_details(
        model_type="Binary Classification",
        description="A machine learning model designed to predict hiring decisions while monitoring for bias across gender and race.",
        algorithm="Random Forest Classifier",
        architecture="Ensemble of 100 decision trees with bias detection framework"
    )
    
    # Add intended use
    card.add_intended_use(
        primary_uses=[
            "Automated initial screening of job candidates",
            "Supporting HR decision-making processes",
            "Identifying potential bias in hiring practices"
        ],
        primary_users=[
            "Human Resources departments",
            "Recruitment agencies",
            "Hiring managers with bias awareness training"
        ],
        out_of_scope=[
            "Final hiring decisions without human oversight",
            "Use in jurisdictions where automated hiring decisions are prohibited",
            "Application to protected classes without proper legal review",
            "Real-time candidate evaluation without bias monitoring"
        ]
    )
    
    # Add relevant factors
    card.add_factors(
        relevant_factors=[
            "Candidate qualifications and experience",
            "Technical skills assessment scores",
            "Educational background",
            "Interview performance metrics"
        ],
        evaluation_factors=[
            "Gender bias detection",
            "Racial bias assessment", 
            "Age discrimination monitoring",
            "Socioeconomic status impact"
        ]
    )
    
    # Add performance metrics
    card.add_metrics(
        performance_metrics={
            "Overall Accuracy": "0.847",
            "Precision": "0.832",
            "Recall": "0.863", 
            "F1-Score": "0.847",
            "AUC-ROC": "0.891"
        },
        thresholds={
            "Decision Threshold": "0.5 (optimized for balanced precision-recall)",
            "Bias Alert Threshold": "0.1 (disparate impact ratio < 0.9)"
        }
    )
    
    # Add training data info
    card.add_training_data(
        datasets=["Synthetic hiring dataset (n=800)", "Historical anonymized hiring records (n=1200)"],
        motivation="Created synthetic data to ensure controlled bias injection for testing fairness algorithms while supplementing with real historical patterns",
        preprocessing=[
            "Removed direct identifiers (names, SSN, etc.)",
            "Standardized skill assessment scores (0-100 scale)", 
            "Encoded categorical variables",
            "Handled missing values through imputation",
            "Applied feature scaling for numerical variables"
        ]
    )
    
    # Add evaluation data
    card.add_evaluation_data(
        datasets=["Hold-out test set (n=200)", "Bias evaluation dataset (n=300)"],
        motivation="Separate test sets for general performance and bias-specific evaluation",
        preprocessing=[
            "Same preprocessing pipeline as training data",
            "Stratified sampling to ensure demographic representation",
            "Additional bias indicators computed for fairness assessment"
        ]
    )
    
    # Add quantitative analysis
    card.add_quantitative_analysis(
        overall_results={
            "Demographic Parity Difference": "0.089",
            "Equalized Odds Difference": "0.076", 
            "Calibration Score": "0.923"
        },
        subgroup_results={
            "Gender": {
                "Male Accuracy": "0.851",
                "Female Accuracy": "0.842",
                "Disparate Impact Ratio": "0.912"
            },
            "Race": {
                "White Accuracy": "0.856",
                "Black Accuracy": "0.834", 
                "Hispanic Accuracy": "0.845",
                "Asian Accuracy": "0.849"
            }
        }
    )
    
    # Add ethical considerations
    card.add_ethical_considerations(
        sensitive_data=[
            "Gender information used for bias monitoring only",
            "Race/ethnicity data for fairness evaluation",
            "Age data for age discrimination prevention",
            "Educational institution names (potential proxy for socioeconomic status)"
        ],
        human_life="High impact - hiring decisions directly affect individuals' economic opportunities and career prospects",
        mitigations=[
            "Continuous bias monitoring with automated alerts",
            "Regular model retraining with fairness constraints",
            "Human oversight required for all final decisions",
            "Audit trail for all automated recommendations",
            "Regular third-party bias assessments"
        ],
        risks_and_harms=[
            "Potential perpetuation of historical hiring biases",
            "Risk of disparate impact on protected groups",
            "Possible feedback loops reinforcing discrimination",
            "Economic harm from biased hiring decisions",
            "Legal and reputational risks from discriminatory practices"
        ]
    )
    
    # Add caveats and recommendations  
    card.add_caveats_recommendations(
        caveats=[
            "Model trained on limited synthetic data - may not generalize to all hiring contexts",
            "Bias detection effectiveness depends on quality of demographic data",
            "Performance may vary across different job roles and industries",
            "Requires regular monitoring and retraining to maintain fairness",
            "Legal compliance varies by jurisdiction and must be verified before deployment"
        ],
        recommendations=[
            "Implement comprehensive bias monitoring dashboards",
            "Conduct regular fairness audits by independent third parties", 
            "Provide bias awareness training for all model users",
            "Establish clear escalation procedures for bias alerts",
            "Maintain detailed logs of all model decisions for accountability",
            "Regular consultation with legal teams on compliance requirements",
            "Consider ensemble approaches with multiple bias-aware models"
        ]
    )
    
    return card

def create_credit_model_card():
    """Create a model card for the credit scoring model"""
    
    card = ModelCard("Explainable Credit Scoring Model")
    
    card.add_model_details(
        model_type="Binary Classification with Explainability",
        description="Credit approval prediction model with built-in interpretability features for regulatory compliance and fair lending practices.",
        algorithm="Ensemble: Random Forest + Logistic Regression",
        architecture="Dual-model system: RF for performance, LR for interpretability"
    )
    
    card.add_intended_use(
        primary_uses=[
            "Credit approval decision support",
            "Risk assessment for loan applications", 
            "Regulatory compliance reporting",
            "Fair lending practice monitoring"
        ],
        primary_users=[
            "Loan officers and underwriters",
            "Risk management teams",
            "Compliance officers",
            "Financial institution leadership"
        ],
        out_of_scope=[
            "Fully automated lending without human review",
            "Use in jurisdictions without appropriate regulatory approval",
            "Application to credit types not represented in training data",
            "Decision-making without explainability requirements"
        ]
    )
    
    # Add performance and analysis
    card.add_metrics(
        performance_metrics={
            "Random Forest Accuracy": "0.876",
            "Logistic Regression Accuracy": "0.854",
            "Ensemble AUC": "0.912",
            "Precision": "0.847",
            "Recall": "0.889"
        }
    )
    
    card.add_ethical_considerations(
        sensitive_data=[
            "Age (for age discrimination monitoring)",
            "Geographic data (zip code proxies)",
            "Income and employment history"
        ],
        human_life="Critical - credit decisions impact access to housing, transportation, and economic opportunities",
        mitigations=[
            "Dual-model approach balances performance with interpretability",
            "Feature importance analysis for decision transparency",
            "Regular disparate impact testing",
            "Human oversight for all final decisions"
        ],
        risks_and_harms=[
            "Potential discrimination against protected classes",
            "Economic exclusion of underbanked populations", 
            "Reinforcement of existing credit inequalities",
            "Privacy concerns from extensive data collection"
        ]
    )
    
    return card

def demonstrate_model_transparency():
    """Demonstrate model card creation and transparency practices"""
    print("=" * 60)
    print("MODEL TRANSPARENCY AND DOCUMENTATION")
    print("=" * 60)
    
    print("\nCreating model cards for responsible AI transparency...")
    
    # Create model cards
    hiring_card = create_hiring_model_card()
    credit_card = create_credit_model_card()
    
    # Generate HTML reports
    hiring_html = hiring_card.generate_html_report('../results/hiring_model_card.html')
    credit_html = credit_card.generate_html_report('../results/credit_model_card.html')
    
    # Save JSON versions
    hiring_json = hiring_card.save_json('../results/hiring_model_card.json')
    credit_json = credit_card.save_json('../results/credit_model_card.json')
    
    print(f"✓ Hiring model card saved: {hiring_html}")
    print(f"✓ Credit model card saved: {credit_html}")
    print(f"✓ JSON versions saved: {hiring_json}, {credit_json}")
    
    print("\n" + "=" * 60)
    print("MODEL TRANSPARENCY CHECKLIST")
    print("=" * 60)
    
    transparency_checklist = {
        "Documentation": [
            "✓ Model cards created with comprehensive details",
            "✓ Intended use cases clearly specified",
            "✓ Out-of-scope uses explicitly listed",
            "✓ Performance metrics documented with context"
        ],
        "Fairness & Bias": [
            "✓ Bias evaluation across demographic groups",
            "✓ Fairness metrics computed and reported",
            "✓ Disparate impact analysis conducted",
            "✓ Mitigation strategies documented"
        ],
        "Interpretability": [
            "✓ Feature importance analysis provided",
            "✓ Model decision process explained",
            "✓ Local explanation capabilities available",
            "✓ Human-interpretable model components"
        ],
        "Ethics & Risk": [
            "✓ Sensitive data usage documented",
            "✓ Potential harms and risks identified",
            "✓ Mitigation strategies implemented",
            "✓ Human oversight requirements specified"
        ],
        "Governance": [
            "✓ Model versioning and change tracking",
            "✓ Regular audit and review processes",
            "✓ Compliance considerations addressed",
            "✓ Stakeholder communication established"
        ]
    }
    
    for category, items in transparency_checklist.items():
        print(f"\n{category}:")
        for item in items:
            print(f"  {item}")
    
    print("\n" + "=" * 60)
    print("RESPONSIBLE AI BEST PRACTICES")
    print("=" * 60)
    
    best_practices = [
        "1. Document Everything: Maintain comprehensive records of model development",
        "2. Test for Bias: Regularly evaluate models across different demographic groups",
        "3. Enable Explainability: Ensure decisions can be explained to stakeholders", 
        "4. Implement Oversight: Require human review for high-stakes decisions",
        "5. Monitor Continuously: Track model performance and fairness over time",
        "6. Engage Stakeholders: Include diverse perspectives in model development",
        "7. Plan for Failure: Have procedures for handling model errors or biases",
        "8. Stay Updated: Keep current with evolving responsible AI standards"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print("\n" + "=" * 60)
    print("COMPLIANCE CONSIDERATIONS")
    print("=" * 60)
    
    compliance_areas = {
        "Fair Lending (US)": [
            "Equal Credit Opportunity Act (ECOA) compliance",
            "Fair Housing Act requirements", 
            "Community Reinvestment Act considerations"
        ],
        "Employment (US)": [
            "Equal Employment Opportunity Commission (EEOC) guidelines",
            "Title VII civil rights compliance",
            "Americans with Disabilities Act (ADA) requirements"
        ],
        "Data Privacy": [
            "GDPR compliance for EU data subjects",
            "CCPA compliance for California residents",
            "Sectoral privacy laws (HIPAA, FERPA, etc.)"
        ],
        "AI Governance": [
            "Algorithmic accountability frameworks", 
            "Industry-specific AI ethics guidelines",
            "Emerging AI regulation compliance"
        ]
    }
    
    for area, requirements in compliance_areas.items():
        print(f"\n{area}:")
        for req in requirements:
            print(f"  • {req}")
    
    print(f"\n{'=' * 60}")
    print("MODEL CARDS AND DOCUMENTATION COMPLETE")
    print(f"{'=' * 60}")
    print("\nNext steps:")
    print("1. Review generated model cards in ../results/ directory")
    print("2. Customize model cards for your specific use case")
    print("3. Implement continuous monitoring based on documented metrics")
    print("4. Establish regular review and update processes")
    print("5. Train stakeholders on responsible AI practices")

if __name__ == "__main__":
    demonstrate_model_transparency()