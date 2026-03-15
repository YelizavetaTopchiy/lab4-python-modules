FROM python:3.12

WORKDIR /Topchii

COPY . /Topchii

RUN pip install googletrans==3.1.0a0
RUN pip install deep-translator
RUN pip install langdetect

CMD ["python", "gtrans3.py"]