import boto3
from namegenv2 import RandomNameGen
import os
from dotenv import load_dotenv


load_dotenv()
#Gather user input
INPUT_NUMBER = int(input('Please enter number of Ec2 instances.....'))
INPUT_DEPARTMENT = input('Please enter your department.......')

ec2test = RandomNameGen(INPUT_NUMBER, INPUT_DEPARTMENT)
ec2newname = ec2test.generate_names()
print(ec2newname)


for names in ec2newname:
    ec2 = boto3.resource('ec2')
    # Define the instance parameters
    AMI_ID = 'ami-0513e1762a1831e15' # Replace with a valid AMI ID for your region
    INSTANCE_TYPE = 't2.micro'
    KEY_NAME = os.getenv('AWS_KEY_NAME') # Replace with an existing key pair name. This will only run locally due to static key pair.
   
    # Launch the instance with tags
    # Instance name created through iteration of ec2newname list
    instances = ec2.create_instances(
        ImageId=AMI_ID,
        InstanceType=INSTANCE_TYPE,
        MinCount=1,
        MaxCount=1,
        KeyName=KEY_NAME,
        TagSpecifications=[
            {
                'ResourceType': 'instance',
                'Tags': [
                    {'Key': 'Name', 'Value': names},
                    {'Key': 'Environment', 'Value': 'Development'}
                ]
            }
        ]
    )

    # Get the first instance object from the response
    instance = instances[0]

    print(f"Launched instance ID: {instance.id}")
    print(f"Instance state: {instance.state['Name']}")
    print(f"Assigned name tag: {names}")

  
