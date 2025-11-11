FROM python:3.13 
WORKDIR /pooh/app
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt
COPY . .
EXPOSE 5000
CMD [ "python", "app.py" ]