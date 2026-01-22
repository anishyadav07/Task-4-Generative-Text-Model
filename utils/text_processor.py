"""
Text processing utilities for the generative text model.
"""

import numpy as np
import re
from typing import Tuple, Dict, List


def clean_text(text: str) -> str:
    """
    Clean and normalize text data.
    
    Args:
        text: Raw text string
        
    Returns:
        Cleaned text string
    """
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters except basic punctuation
    text = re.sub(r'[^a-z0-9\s\.\,\!\?\'\"]', '', text)
    
    return text.strip()


def build_vocab(text: str) -> Tuple[Dict[str, int], Dict[int, str]]:
    """
    Build character-level vocabulary from text.
    
    Args:
        text: Input text
        
    Returns:
        Tuple of (char_to_idx, idx_to_char) dictionaries
    """
    unique_chars = sorted(set(text))
    
    char_to_idx = {char: idx for idx, char in enumerate(unique_chars)}
    idx_to_char = {idx: char for char, idx in char_to_idx.items()}
    
    return char_to_idx, idx_to_char


def create_sequences(text: str, char_to_idx: Dict[str, int], 
                     seq_length: int = 100) -> Tuple[np.ndarray, np.ndarray]:
    """
    Create input-output sequences for training.
    
    Args:
        text: Input text
        char_to_idx: Character to index mapping
        seq_length: Length of input sequences
        
    Returns:
        Tuple of (X, y) arrays
    """
    X = []
    y = []
    
    for i in range(len(text) - seq_length):
        input_seq = text[i:i + seq_length]
        output_char = text[i + seq_length]
        
        X.append([char_to_idx[char] for char in input_seq])
        y.append(char_to_idx[output_char])
    
    return np.array(X), np.array(y)


def sample_next_char(predictions: np.ndarray, idx_to_char: Dict[int, str], 
                    temperature: float = 1.0) -> str:
    """
    Sample next character from predictions using temperature scaling.
    
    Args:
        predictions: Probability distribution from model
        idx_to_char: Index to character mapping
        temperature: Sampling temperature (higher = more random)
        
    Returns:
        Sampled character
    """
    # Apply temperature scaling
    predictions = np.asarray(predictions).astype('float64')
    predictions = np.log(predictions + 1e-10) / temperature
    predictions = np.exp(predictions) / np.sum(np.exp(predictions))
    
    # Sample from distribution
    sampled_idx = np.random.choice(len(predictions), p=predictions)
    
    return idx_to_char[sampled_idx]
