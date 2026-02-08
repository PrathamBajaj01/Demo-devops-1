FROM public.ecr.aws/lambda/python:3.11

# Copy dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy Lambda code
COPY app.py .

# Set the Lambda handler
CMD ["app.lambda_handler"]
