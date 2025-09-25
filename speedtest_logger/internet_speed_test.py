from datetime import datetime
import time
import speedtest 
import csv


STATUS_OUTPUT_FILE = '/output/status.txt'
DATA_FILE = '/output/status.csv'
SECONDS_BETWEEN_LOOPS = 1


def write_status(output_file, output):
    with open(output_file, 'a') as writer:
        writer.write(output)

def write_to_file(output) :
    """Append the output text to a log file.

    Args:
        output_file (str): Path to the text log file.
        output (str): The content to write to the file.
    """

    with open(DATA_FILE, 'a') as write_file:
        columns = ['Date', 'Time', 'Download', 'Upload']
        writer = csv.DictWriter(write_file, fieldnames=columns)
        writer.writerow(output)


def test_speed(current_time):
    """Append the speed test results as a row in a CSV file.

    Args:
    output (dict): Dictionary containing Date, Time, Download, and Upload keys.
    """

    SPEED_DIVISOR = 10000

    st = speedtest.Speedtest()
    download_time = st.download()
    upload_time = st.upload()
    today = datetime.now().date()

    output = {
        "Date" : today,
        "Time" : current_time,
        "Download" : round((download_time/SPEED_DIVISOR), 2),
        "Upload" : round((upload_time / SPEED_DIVISOR), 2)
    }

    write_status(STATUS_OUTPUT_FILE, "Trial time : {} completed\n{}\n".format(current_time, output))
    write_to_file(output)

def timed_run_script():
    """Run a speed test and log the results.

    Args:
        current_time (str): The time at which the test is run (formatted as 'HH:MM').
    """

    last_minute = None
    while True:
        current_time = datetime.now().strftime('%M')
        if current_time != last_minute:
            test_speed(current_time)
            last_minute = current_time
        
        time.sleep(1)



if __name__ == '__main__':
    timed_run_script()