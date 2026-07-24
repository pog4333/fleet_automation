#step1 enviroment imports
import pathlib
import re
import sys
#step2 Define path
timestamp = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}"
project = pathlib.Path("/origr/OneDrive/Desktop/projects/fleet_automation")
logs = project/"input_logs"
output = project/"master_diagnostics"/"output_file.txt"
#step3 directory scanning
logs_id=list(logs.glob('*.txt'))
#step4 file processing loop
for log in logs_id:
    file = (log)
    with open(file,'r') as f:
#step5 line by line analysis
        for line in f:
            if "CRITICAL_ERROR" in line:
                time = re.search(timestamp,line)
                with open(output,'a') as o:
                    o.write(time.group()+'\n') 
            elif ("PAYLOAD:" in line ) and ("GPS" not in line):
                time = re.search(timestamp,line)
                with open(output, 'a') as o:
                    o.write(time.group()+'\n')
                

