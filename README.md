# Orkuz Agent

A Python-based AI coding assistant powered by Google's Gemini AI model. This agent can interact with your local file system to help with coding tasks, file management, and project development.

## Features

- **File System Operations**: List directories, read file contents, and write files
- **Code Execution**: Run Python files with optional arguments
- **AI-Powered Assistance**: Uses Google Gemini 2.5 Flash model for intelligent responses
- **Security**: Sandboxed operations within a specified working directory
- **Verbose Mode**: Optional detailed logging of operations and token usage

## Available Functions

The agent has access to the following functions:

1. **`get_files_info`** - List files and directories in a specified path
2. **`get_file_content`** - Read and return the contents of a file
3. **`run_python_file`** - Execute Python files with optional command-line arguments
4. **`write_file`** - Create or overwrite files with specified content

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd orkuz_agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or if using the project file:
   ```bash
   pip install -e .
   ```

3. **Set up environment variables**:
   Create a `.env` file in the project root and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Usage

### Basic Usage

```bash
python main.py "Your prompt here"
```

### With Verbose Output

```bash
python main.py "Your prompt here" --verbose
```

### Examples

1. **List files in a directory**:
   ```bash
   python main.py "Show me all the files in the current directory"
   ```

2. **Read a file**:
   ```bash
   python main.py "Read the contents of main.py"
   ```

3. **Run a Python script**:
   ```bash
   python main.py "Run the calculator tests"
   ```

4. **Create or modify files**:
   ```bash
   python main.py "Create a new Python file called hello.py that prints 'Hello, World!'"
   ```

## Configuration

The agent's behavior can be configured in `config.py`:

- **`MODEL_NAME`**: The Gemini model to use (default: `gemini-2.5-flash`)
- **`MAX_CHARS`**: Maximum characters to read from files (default: 10,000)
- **`MAX_ITERS`**: Maximum iterations for function calls (default: 20)

## Project Structure

```
orkuz_agent/
├── main.py              # Main entry point
├── config.py            # Configuration settings
├── prompts.py           # System prompts for the AI
├── call_function.py     # Function calling logic
├── functions/           # Available functions
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
├── calculator/          # Example project (working directory)
└── tests/               # Test files
```

## Security Features

- **Sandboxed Operations**: All file operations are restricted to the specified working directory
- **Path Validation**: Prevents directory traversal attacks
- **File Size Limits**: Limits file reading to prevent memory issues
- **Safe Execution**: Python file execution is controlled and monitored

## Working Directory

By default, the agent operates within the `./calculator` directory. This is configured in `call_function.py` and can be modified as needed. All file paths provided to the agent should be relative to this working directory.

## Error Handling

The agent includes comprehensive error handling for:
- Invalid file paths
- Missing files
- Permission errors
- API failures
- Malformed responses

## Requirements

- Python 3.13+
- Google Gemini API key
- Dependencies listed in `pyproject.toml`

## Testing

The project includes test files for validating functionality:

- `test_get_file_content.py` - Tests file reading capabilities
- `test_get_files_info.py` - Tests directory listing
- `test_run_python_file.py` - Tests Python execution
- `test_write_file.py` - Tests file writing

Run tests with:
```bash
python -m pytest
```

## Example Calculator Project

The repository includes a sample calculator project in the `calculator/` directory that demonstrates the agent's capabilities:

- Basic arithmetic operations
- JSON output formatting
- Comprehensive test suite
- Error handling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions, please [create an issue](link-to-issues) in the repository.