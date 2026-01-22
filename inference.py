"""
Quick start guide for the Generative Text Model.
This script demonstrates basic usage of the trained model.
"""

import json
import numpy as np
import tensorflow as tf
from pathlib import Path


def load_model_and_config(model_path='models/lstm_text_generator', config_path='models/config.json'):
    """Load the trained model and configuration."""
    try:
        model = tf.keras.models.load_model(model_path)
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Restore idx_to_char (convert string keys back to integers)
        idx_to_char = {int(k): v for k, v in config['idx_to_char'].items()}
        
        return model, config, idx_to_char
    except FileNotFoundError:
        print("Error: Model files not found. Please run the notebook first to train and save the model.")
        return None, None, None


def generate_text(model, prompt, char_to_idx, idx_to_char, seq_length, 
                 length=500, temperature=0.7):
    """Generate text based on a prompt."""
    
    # Validate prompt
    if not prompt:
        print("Error: Prompt cannot be empty")
        return ""
    
    # Pad or truncate prompt to seq_length
    if len(prompt) < seq_length:
        prompt = prompt + ' ' * (seq_length - len(prompt))
    else:
        prompt = prompt[-seq_length:]
    
    generated = prompt
    
    for i in range(length):
        # Get the last seq_length characters
        input_text = generated[-seq_length:]
        
        # Convert to indices
        input_indices = np.array([[char_to_idx.get(char, 0) for char in input_text]])
        
        # Predict next character
        predictions = model.predict(input_indices, verbose=0)
        
        # Sample next character with temperature
        pred = np.asarray(predictions[0]).astype('float64')
        pred = np.log(pred + 1e-10) / temperature
        pred = np.exp(pred) / np.sum(np.exp(pred))
        next_char_idx = np.random.choice(len(pred), p=pred)
        next_char = idx_to_char[next_char_idx]
        
        # Append to generated text
        generated += next_char
        
        # Progress indicator
        if (i + 1) % 100 == 0:
            print(f"Generated {i + 1}/{length} characters...", end='\r')
    
    print()  # New line after progress
    return generated[len(prompt):]  # Return only generated part


def main():
    """Main function to demonstrate text generation."""
    
    print("="*80)
    print("GENERATIVE TEXT MODEL - QUICK START")
    print("="*80)
    
    # Load model
    print("\nLoading model and configuration...")
    model, config, idx_to_char = load_model_and_config()
    
    if model is None:
        return
    
    print("✓ Model loaded successfully!")
    print(f"  - Vocabulary size: {config['vocab_size']}")
    print(f"  - Sequence length: {config['seq_length']}")
    
    # Generate text examples
    examples = [
        ("to be or not", "Classic prompt"),
        ("the quality of", "Literary prompt"),
        ("love is", "Emotional prompt"),
    ]
    
    print("\n" + "="*80)
    print("GENERATING TEXT EXAMPLES")
    print("="*80)
    
    for prompt, description in examples:
        print(f"\n[{description}]")
        print(f"Prompt: '{prompt}'")
        print("-" * 80)
        
        generated = generate_text(
            model, prompt,
            config['char_to_idx'],
            idx_to_char,
            config['seq_length'],
            length=300,
            temperature=0.7
        )
        
        print(f"\nGenerated: {prompt}{generated[:200]}...")
    
    print("\n" + "="*80)
    print("TEXT GENERATION COMPLETE")
    print("="*80)
    
    # Interactive mode
    print("\nWould you like to try your own prompt? (y/n): ", end="")
    if input().lower() == 'y':
        while True:
            user_prompt = input("\nEnter your prompt (or 'quit' to exit): ").strip()
            
            if user_prompt.lower() == 'quit':
                break
            
            if not user_prompt:
                print("Prompt cannot be empty. Please try again.")
                continue
            
            temp = input("Temperature (0.5-1.5, default 0.7): ").strip()
            try:
                temperature = float(temp) if temp else 0.7
            except ValueError:
                print("Invalid temperature. Using default 0.7")
                temperature = 0.7
            
            print("\nGenerating...")
            generated = generate_text(
                model, user_prompt,
                config['char_to_idx'],
                idx_to_char,
                config['seq_length'],
                length=300,
                temperature=temperature
            )
            
            print(f"\n{user_prompt}{generated}")
    
    print("\nThank you for using the Generative Text Model!")


if __name__ == "__main__":
    main()
