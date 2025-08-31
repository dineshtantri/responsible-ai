#!/usr/bin/env python3
"""
Responsible AI Learning Framework
Main script to run all examples and demonstrations
"""

import os
import sys
import subprocess
from pathlib import Path

def run_example(script_name, description):
    """Run a single example script"""
    print(f"\n{'='*60}")
    print(f"RUNNING: {description}")
    print(f"Script: {script_name}")
    print(f"{'='*60}")
    
    try:
        # Change to the examples directory
        script_path = Path("examples") / script_name
        if script_path.exists():
            result = subprocess.run([sys.executable, str(script_path)], 
                                  capture_output=True, text=True, cwd=".")
            
            if result.returncode == 0:
                print("✓ SUCCESS")
                print(result.stdout)
            else:
                print("✗ FAILED")
                print("STDOUT:", result.stdout)
                print("STDERR:", result.stderr)
        else:
            print(f"✗ Script not found: {script_path}")
            
    except Exception as e:
        print(f"✗ Error running {script_name}: {e}")

def run_utility(script_name, description):
    """Run a utility script"""
    print(f"\n{'='*60}")
    print(f"RUNNING: {description}")
    print(f"Script: {script_name}")
    print(f"{'='*60}")
    
    try:
        script_path = Path("utils") / script_name
        if script_path.exists():
            result = subprocess.run([sys.executable, str(script_path)], 
                                  capture_output=True, text=True, cwd=".")
            
            if result.returncode == 0:
                print("✓ SUCCESS")
                print(result.stdout)
            else:
                print("✗ FAILED") 
                print("STDOUT:", result.stdout)
                print("STDERR:", result.stderr)
        else:
            print(f"✗ Script not found: {script_path}")
            
    except Exception as e:
        print(f"✗ Error running {script_name}: {e}")

def main():
    """Main function to run all responsible AI examples"""
    print("RESPONSIBLE AI LEARNING FRAMEWORK")
    print("Comprehensive hands-on examples for ethical AI development")
    print(f"{'='*80}")
    
    # Create directories if they don't exist
    directories = ["data", "results", "examples", "utils", "notebooks"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    # List of examples to run
    examples = [
        ("bias_detection.py", "Bias Detection in Hiring Datasets"),
        ("explainable_ai.py", "Explainable AI with Credit Scoring"),
        ("privacy_techniques.py", "Privacy-Preserving Machine Learning"),
    ]
    
    # List of utilities to run  
    utilities = [
        ("fairness_metrics.py", "Fairness Metrics Demonstration"),
        ("model_cards.py", "Model Cards and Transparency Documentation"),
    ]
    
    print(f"\nRunning {len(examples)} main examples...")
    
    # Run main examples
    for script, description in examples:
        run_example(script, description)
    
    print(f"\nRunning {len(utilities)} utility demonstrations...")
    
    # Run utilities
    for script, description in utilities:
        run_utility(script, description)
    
    # Summary
    print(f"\n{'='*80}")
    print("RESPONSIBLE AI LEARNING COMPLETE")
    print(f"{'='*80}")
    
    print("\nWhat you've learned:")
    print("✓ Bias Detection: How to identify and measure bias in ML models")
    print("✓ Fairness Metrics: Comprehensive evaluation of model fairness")
    print("✓ Explainable AI: Making AI decisions interpretable and transparent")
    print("✓ Privacy Techniques: Protecting individual privacy in ML")
    print("✓ Model Documentation: Creating transparency through model cards")
    
    print("\nGenerated outputs:")
    print("• Synthetic datasets in data/ directory")
    print("• Visualizations in results/ directory") 
    print("• Model cards in results/ directory")
    print("• Analysis reports and metrics")
    
    print("\nNext steps:")
    print("1. Explore the generated files and visualizations")
    print("2. Modify the examples with your own datasets")
    print("3. Implement these techniques in your real-world projects")
    print("4. Stay updated with responsible AI best practices")
    print("5. Consider regulatory compliance for your use cases")
    
    print("\nKey takeaways for responsible AI:")
    print("• Always test for bias across demographic groups")
    print("• Prioritize explainability in high-stakes decisions")
    print("• Implement privacy-by-design principles") 
    print("• Document everything with model cards")
    print("• Continuously monitor models in production")
    print("• Engage diverse stakeholders in AI development")

if __name__ == "__main__":
    main()