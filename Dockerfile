# escape=`
FROM mcr.microsoft.com/windows/python:3.9

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download dataset into the image so it is available offline
RUN powershell -Command Invoke-WebRequest -Uri https://raw.githubusercontent.com/mwaskom/seaborn-data/master/mpg.csv -OutFile auto-mpg.csv

# Copy application source
COPY app.py .

CMD ["python", "app.py"]
