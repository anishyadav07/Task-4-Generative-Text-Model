# Generative Text Model Using LSTM

A deep learning project that demonstrates how to build and train an LSTM-based generative text model capable of generating coherent text based on user prompts.

## Project Overview

This project implements a character-level LSTM neural network that learns patterns from input text and generates new text sequences. The model can be trained on any text corpus and generates contextually relevant text based on provided prompts.

### Key Features

- **Character-level text generation**: Generates text one character at a time using LSTM
- **Temperature-based sampling**: Control text creativity vs. coherence with temperature parameter
- **Pre-trained model**: Includes pre-trained model trained on Shakespeare text
- **Easy to use**: Simple API for text generation
- **GPU support**: Optimized for both CPU and GPU training
- **GitHub ready**: Complete project structure for version control

## Architecture

The LSTM model consists of:

```
Input (seq_length)
    ↓
Embedding Layer (128 units)
    ↓
LSTM Layer (256 units, return_sequences=True)
    ↓
Dropout (0.2)
    ↓
LSTM Layer (256 units)
    ↓
Dropout (0.2)
    ↓
Dense Layer (256 units, ReLU)
    ↓
Dropout (0.2)
    ↓
Output Dense Layer (vocab_size, Softmax)
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip or conda

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/generative-text-model.git
   cd generative-text-model
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # Using venv
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Optional: GPU Support**
   
   For GPU acceleration, install CUDA-enabled TensorFlow:
   ```bash
   pip install tensorflow[and-cuda]
   ```

## Usage

### Running the Jupyter Notebook

```bash
jupyter notebook Text_Generation_LSTM.ipynb
```

The notebook includes:
- Data loading and preprocessing
- Model architecture and training
- Text generation with different prompts
- Model evaluation and visualization
- Saving/loading the trained model

### Training Your Own Model

```python
from utils.text_processor import clean_text, build_vocab, create_sequences

# Load your text
with open('your_text.txt', 'r') as f:
    text = f.read()

# Create sequences
char_to_idx, idx_to_char = build_vocab(text)
X, y = create_sequences(text, char_to_idx, seq_length=100)

# Train (see notebook for full implementation)
model.fit(X, y, epochs=20, batch_size=64, validation_split=0.2)
```

### Generating Text

```python
from Text_Generation_LSTM import generate_text

# Generate text with a prompt
prompt = "to be or not to be"
generated = generate_text(model, prompt, length=500, temperature=0.7)
print(generated)
```

## Project Structure

```
generative-text-model/
├── Text_Generation_LSTM.ipynb    # Main notebook with complete implementation
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── .gitignore                   # Git ignore file
├── utils/
│   ├── __init__.py
│   └── text_processor.py        # Text processing utilities
├── data/
│   └── shakespeare.txt          # Sample training data
└── models/
    ├── lstm_text_generator/     # Saved model directory
    ├── config.json              # Model configuration
    └── character_mappings.pkl   # Character mappings
```

## Parameters and Configuration

### Training Parameters

- **seq_length**: Length of input sequences (default: 100)
- **epochs**: Number of training iterations (default: 20)
- **batch_size**: Samples per batch (default: 64)
- **validation_split**: Fraction of data for validation (default: 0.2)
- **learning_rate**: Adam optimizer learning rate (default: 0.001)

### Generation Parameters

- **length**: Number of characters to generate (default: 500)
- **temperature**: Sampling temperature
  - < 1.0: More deterministic/coherent
  - = 1.0: Neutral
  - > 1.0: More random/creative

## Results

The model learns to:
- Generate grammatically consistent text
- Maintain character-level patterns
- Follow stylistic conventions of the training text
- Produce coherent sequences with appropriate punctuation

### Example Outputs

Training on Shakespeare text:

```
Prompt: "to be or not to be"
Output: "to be or not to be that is the question
whether tis nobler in the mind to suffer
the slings and arrows of outrageous fortune..."
```

## Model Performance

- **Loss**: Decreases with training (model learns better patterns)
- **Accuracy**: Character prediction accuracy improves during training
- **Generation Quality**: Improves with more training data and epochs

## Troubleshooting

### Out of Memory Errors
- Reduce `batch_size` in training
- Reduce `seq_length` for shorter sequences
- Use smaller LSTM units

### Poor Generation Quality
- Train for more epochs (increase `patience` in early stopping)
- Provide more training data
- Adjust temperature parameter (try 0.5-0.8)

### GPU Not Detected
```python
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))
```

## Future Improvements

- [ ] Implement word-level tokenization for better quality
- [ ] Add attention mechanisms
- [ ] Implement beam search for better decoding
- [ ] Create a web interface for text generation
- [ ] Fine-tune on domain-specific texts
- [ ] Add multi-language support

## Technical Details

### Why Character-Level?
- Simpler to implement
- Works without pre-trained tokenizers
- Can generate any character including punctuation
- Smaller model size

### Why LSTM?
- Better at capturing long-term dependencies than vanilla RNN
- Prevents vanishing gradient problem
- Good balance between complexity and performance

## Dependencies

- **TensorFlow/Keras**: Deep learning framework
- **NumPy**: Numerical computing
- **Matplotlib**: Visualization
- **Jupyter**: Interactive notebooks

## Performance Notes

- **Training time**: ~5-30 minutes on CPU, ~1-5 minutes on GPU
- **Model size**: ~50-100 MB
- **Memory requirement**: ~4GB RAM minimum

## References

- Graves, A. (2013). "Generating Sequences With Recurrent Neural Networks"
- LeCun et al. (2015). "Deep Learning"
- TensorFlow Documentation: https://www.tensorflow.org/

## License

MIT License - Feel free to use this project for educational and research purposes.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Citation

If you use this project in your research, please cite:

```bibtex
@misc{lstm_text_generation,
  title={Generative Text Model Using LSTM},
  author={Your Name},
  year={2024},
  url={https://github.com/yourusername/generative-text-model}
}
```

## Acknowledgments

- Shakespeare text corpus from Project Gutenberg
- Inspired by Andrej Karpathy's char-rnn work
- TensorFlow and Keras communities

## Contact

For questions or suggestions, feel free to open an issue or reach out.

---

**Happy text generation! 🚀**
