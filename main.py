
import json
from openai import OpenAI
from dotenv import load_dotenv

# Step 1: Load the API key
load_dotenv()

# Step 2: Connect to the AI model
client = OpenAI()

# Step 3: Create our Python tool function
def get_product_price(product_name):

    with open("products.json", "r", encoding="utf-8") as file:
        products = json.load(file)

    product_name = product_name.lower().strip()

    price = products.get(product_name)

    if price is None:
        return json.dumps({
            "error": "Product not found"
        })

    return json.dumps({
        "product": product_name,
        "price_lkr": price
    })


# Step 4: Describe the tool to the AI model
tools = [
    {
        "type": "function",
        "name": "get_product_price",
        "description": "Find the price of a product from the local products.json file.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": "The name of the product"
                }
            },
            "required": ["product_name"],
            "additionalProperties": False
        },
        "strict": True
    }
]


# Step 5: Ask the user for a question
question = input("Ask AI about a product price: ")


# Step 6: Send the question and tool definition to AI
response = client.responses.create(
    model="gpt-6.2-astra",
    input=question,
    tools=tools,
    tool_choice="required"
)


# Step 7: Check whether AI requested a tool
tool_outputs = []

for item in response.output:

    if item.type == "function_call":

        arguments = json.loads(item.arguments)

        product_name = arguments["product_name"]

        # Step 8: Execute the Python function
        result = get_product_price(product_name)

        print("\nTool called: get_product_price")

        tool_outputs.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": result
        })


# Step 9: Send the tool result back to AI
if tool_outputs:

    final_response = client.responses.create(
        model="gpt-6.2-astra",
        input=[
            {"role": "user", "content": question},
            *response.output,
            *tool_outputs
        ],
        tools=tools
    )

    # Step 10: Display the final AI answer
    print("\nAI Answer:")
    print(final_response.output_text)

else:
    print(response.output_text)
