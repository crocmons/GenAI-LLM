import boto3
import json

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='ap-south-1',
)

modelId = 'amazon.titan-text-express-v1'

def lambda_handler(event, context):
    print('Event: ', json.dumps(event))
    reqBody = json.loads(event['body'])

    prompt = reqBody['prompt']

    body = {
        "inputText": prompt,
        "textGenerationConfig": {
            "maxTokenCount": 4096,
            "stopSequences": [],
            "temperature": 0,
            "topP": 1
        }
    }

    bedrock_response = bedrock.invoke_model(
        modelId=modelId,
        body=json.dumps(body),
        contentType='application/json',
        accept="application/json"
    )

    # Process the response to extract only the answer
    output_text = json.loads(bedrock_response['body'].read())['results'][0]['outputText']
    
    # Assuming the response is in the format "Bot: Answer here", you can split by "Bot: " and take the answer part
    answer = output_text.split('Bot: ')[-1].strip()

    apiResponse = {
        "statusCode": 200,
        "body": json.dumps({
            'inputText': prompt,
            'response': answer  # Return only the answer
        })
    }
    return apiResponse
