"""Week 4 assignment: test result classifier.

Map a status code and a response time to PASS, FAIL or INVESTIGATE.

Run it from the python-foundations folder:
    python week04_conditions/result_classifier.py
"""

# TODO 1: complete the decision table in notes.md BEFORE writing any code.
# done
# TODO 2: read a status code and a response time in milliseconds.
status_code = int(input('Status Code: '))
response_time_ms = int(input('Response Time(ms): '))
# TODO 3: implement your table. Include rules that combine several conditions,
#         for example "correct status but slow response".
if(status_code == 200 and response_time_ms<500):
    print('Successful status and fast response')
elif(status_code == 200 and 500 >=response_time_ms<= 1000):
     print('Successful status at the assumed response-time limit')
elif(status_code == 200 and  response_time_ms> 1000):
     print('Successful status, but response is slow')
elif(status_code != 200 ):
      print(f'Failed with {status_code}')
# TODO 4: run one example for every row and compare it with the table.
