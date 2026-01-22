"""
Helper module for initializing the project and checking dependencies.
"""

import sys
import subprocess
from pathlib import Path


def check_dependencies():
    """Check if all required packages are installed."""
    required_packages = {
        'tensorflow': 'TensorFlow',
        'numpy': 'NumPy',
        'matplotlib': 'Matplotlib',
    }
    
    print("Checking dependencies...")
    print("-" * 50)
    
    missing = []
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {name} is installed")
        except ImportError:
            print(f"✗ {name} is NOT installed")
            missing.append(package)
    
    print("-" * 50)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("\nTo install missing packages, run:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\nAll dependencies are satisfied!")
    return True


def create_directories():
    """Create necessary project directories."""
    directories = ['data', 'models', 'utils']
    
    print("\nCreating directories...")
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Created/verified '{directory}' directory")


def setup_project():
    """Run full project setup."""
    print("="*50)
    print("GENERATIVE TEXT MODEL - PROJECT SETUP")
    print("="*50)
    
    # Check dependencies
    if not check_dependencies():
        print("\nPlease install missing dependencies first.")
        return False
    
    # Create directories
    create_directories()
    
    print("\n" + "="*50)
    print("SETUP COMPLETE!")
    print("="*50)
    print("\nNext steps:")
    print("1. Run the notebook: jupyter notebook Text_Generation_LSTM.ipynb")
    print("2. Or use inference.py to generate text: python inference.py")
    print("3. See README.md for more information")
    
    return True


if __name__ == "__main__":
    setup_project()
