# AI Product Price Finder 🤖

## 1. Project Overview

AI Product Price Finder is a beginner-friendly Python project that demonstrates how an AI model can use an external Python function to retrieve product prices from a local JSON file.

The project uses OpenAI Function Calling to allow the AI model to request product information from our local data.

## 2. Technologies Used

- Python
- OpenAI API
- JSON
- VS Code
- GitHub

## 3. Project Structure

```text
AI-Tool-Using-Assistant/
│
├── main.py
├── products.json
├── .env
├── .gitignore
└── README.md
```

## 4. How the Project Works

The application follows a tool-use loop where the AI model requests a Python function, receives the result, and generates a final answer.

### Step 1: Load the API Key

The `load_dotenv()` function loads the OpenAI API key from the `.env` file.

### Step 2: Connect to the AI Model

The OpenAI client establishes a connection to the OpenAI API.

### Step 3: Create a Python Tool Function

The `get_product_price()` function reads the `products.json` file and searches for the requested product.

### Step 4: Describe the Tool to AI

The tool definition explains the function name, description, and required arguments to the AI model.

### Step 5: Get User Input

The user enters a question about a product.

Example: "What is the price of a laptop?"

### Step 6: Send the Request to AI

The question and tool definition are sent to the AI model using the Responses API.

### Step 7: Check for a Function Call

The program checks whether the AI model has requested the `get_product_price()` function.

### Step 8: Execute the Python Function

Python executes the requested function and searches the local JSON file for the product price.

### Step 9: Return the Tool Result to AI

The function result is sent back to the AI model using `function_call_output`.

### Step 10: Display the Final Answer

The AI model generates a natural-language response using the retrieved product information.

## 5. Sample Product Data

The `products.json` file contains sample product information:

| Product | Price (LKR) |
|---|---:|
| Laptop | 160,000 |
| Mobile | 90,000 |
| Headphones | 12,000 |
| Keyboard | 8,000 |
| Mouse | 4,000 |

## 6. Example Interaction

**User:**
What is the price of a laptop?

**Python Tool:**
get_product_price("laptop")

**Tool Result:**
LKR 160,000

**AI Response:**
The price of the laptop is LKR 150,000.

7. Installation and Setup
Step 1: Install Python Packages
pip install openai python-dotenv

Step 2: Configure the API Key
Create a .env file and add your OpenAI API key:
OPENAI_API_KEY=your_api_key_here

Step 3: Run the Application
python main.py

Step 4: Enter a Product Question
Ask the AI model about a product price.

8. Security
The .env file contains the secret API key. It should never be uploaded to GitHub.
The .gitignore file prevents sensitive information from being committed to the repository.

9. Learning Outcomes
Through this project, I learned:
How AI models use external Python functions.
How function calling works.
How to read and retrieve data from JSON files.
How to pass tool results back to an AI model.
How the AI tool-use loop works.
How to connect Python applications with an AI API.

10. Conclusion

This project demonstrates the basic concept of AI tool use and function calling. It shows how an AI model can interact with external Python functions to retrieve information and provide meaningful answers to users.

Project Name: AI Product Price Finder

Author: Aathmika