# lambda-functions
### Automated Infra deployment:
	1. Use Cloudformation template given below and deploy it
	2. Lambda function-->Configuration (Add trigger to S3:project01-rawdata)
	3. Zip the entire code base of this library & Use deploy zip option on AWS lambda and browse this zip file

### Manual Infra deployment:
	1. Create 2 storage accounts (project01-rawdata & project01-processeddata)
	2. Create role LambdaImageProcessorRole & assign permission policy as AWSLambdaBasicExecutionRole & AmazonS3FullAccess
	3. Create Lambda function ImageProcessor
	4. Zip the entire code base of this library & Use deploy zip option on AWS lambda and browse this zip file
	5. Lambda function-->Configuration (Increase timeout to 1 min)
    6. Lambda function-->Configuration (Add trigger to S3:project01-rawdata)

### Deploy function & Testing
    1. Click on Deploy function to update the changes.
	2. Test by uploading image file having no spaces in the name in project01-rawdata bucket
	3. It should create compressed image and store in project01-processeddata bucket


# CloudFormation Template
```yaml
AWSTemplateFormatVersion: '2010-09-09'

Description: Image Processing Lambda Application

Parameters:

  RawDataBucketName:
    Type: String
    Default: project01-rawdata

  ProcessedDataBucketName:
    Type: String
    Default: project01-processeddata

Resources:

  #########################################
  # Raw Data Bucket
  #########################################

  RawDataBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: !Ref RawDataBucketName


  #########################################
  # Processed Data Bucket
  #########################################

  ProcessedDataBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: !Ref ProcessedDataBucketName

  #########################################
  # IAM Role
  #########################################

  LambdaExecutionRole:
    Type: AWS::IAM::Role
    Properties:
      RoleName: LambdaImageProcessorRole

      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Effect: Allow
            Principal:
              Service:
                - lambda.amazonaws.com
            Action:
              - sts:AssumeRole

      ManagedPolicyArns:
        - arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole

      Policies:
        - PolicyName: S3AccessPolicy
          PolicyDocument:
            Version: '2012-10-17'
            Statement:

              - Effect: Allow
                Action:
                  - s3:GetObject
                  - s3:ListBucket
                Resource:
                  - !GetAtt RawDataBucket.Arn
                  - !Sub '${RawDataBucket.Arn}/*'

              - Effect: Allow
                Action:
                  - s3:GetObject
                  - s3:PutObject
                Resource:
                  - !Sub '${ProcessedDataBucket.Arn}/*'

  #########################################
  # Lambda Function
  #########################################

  ImageProcessorFunction:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: ImageProcessor
      Runtime: python3.13
      Handler: lambda_function.lambda_handler
      Role: !GetAtt LambdaExecutionRole.Arn
      Timeout: 60
      MemorySize: 512

      Environment:
        Variables:
          DESTINATION_BUCKET: !Ref ProcessedDataBucketName

      # Placeholder code
      Code:
        ZipFile: |
          def lambda_handler(event, context):
              return {
                  "statusCode": 200,
                  "body": "Placeholder function. Upload actual code package."
              }

  #########################################
  # Permission for S3
  #########################################

  LambdaInvokePermission:
    Type: AWS::Lambda::Permission
    Properties:
      FunctionName: !Ref ImageProcessorFunction
      Action: lambda:InvokeFunction
      Principal: s3.amazonaws.com
      SourceArn: !GetAtt RawDataBucket.Arn


Outputs:

  RawDataBucket:
    Value: !Ref RawDataBucket

  ProcessedDataBucket:
    Value: !Ref ProcessedDataBucket

  LambdaFunction:
    Value: !Ref ImageProcessorFunction

  LambdaRole:
    Value: !GetAtt LambdaExecutionRole.Arn
