# lambda-functions
	1. Create 2 storage accounts (project01-rawdata & project01-processeddata)
	2. Create role LambdaImageProcessorRole & assign permission policy as AWSLambdaBasicExecutionRole & AmazonS3FullAccess
	3. Create Lambda function ImageProcessor
	4. Zip the entire code base of this library & Use deploy zip option on AWS lambda and browse this zip file
	5. Lambda function-->Configuration (Increase timeout to 1 min)
    6. Lambda function-->Configuration (Add trigger to S3:project01-rawdata)
    7. Deploy function to lambda
    8. Test by uploading image file having no spaces in the name in project01-rawdata bucket
