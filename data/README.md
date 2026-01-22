# Data Directory

This directory contains training data for the generative text model.

## Usage

Place your text files here before training the model:

```
data/
├── shakespeare.txt    # Default training data (auto-downloaded)
├── your_text.txt      # Your custom training data
└── README.md
```

## Data Format

Text files should be:
- Plain text files (.txt)
- UTF-8 encoded
- No minimum size (but larger datasets generally produce better results)
- Can contain any characters (the model learns character-level patterns)

## Recommended Data Sources

- **Project Gutenberg**: https://www.gutenberg.org/ (Large collection of public domain books)
- **Wikipedia dumps**: https://dumps.wikimedia.org/
- **ArXiv papers**: https://arxiv.org/
- **Code repositories**: Source code for learning programming patterns

## Data Preparation Tips

1. **Combine multiple files**: Concatenate multiple text files for more diverse training
2. **Clean text**: Remove HTML tags, special formatting if needed
3. **Encoding**: Ensure UTF-8 encoding for consistent processing
4. **Size**: 1MB-100MB of text generally gives good results

## Example

To train on a custom text file:

1. Place your file in this directory as `my_data.txt`
2. Open the notebook and modify the file path
3. Run the training cells

## License

Ensure you have the right to use any training data. Most Project Gutenberg texts are public domain.
