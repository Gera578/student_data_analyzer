#In this file we will read the file and verify each column has the right information and datatype
#in another dataset_analizer we will use the file made here
import csv

def load_clean_data(file_name):
    with open(file_name, newline='') as f:
        file = csv.reader(f)
        header = next(file)
        
        data = []
        for row in file:
            try:
                clean_row = [
                            int(row[0]),   # sid
                            int(row[1]),   # age
                            float(row[2]), # study_hours
                            int(row[3]),   # absences
                            int(row[4]),   # g1
                            int(row[5]),   # g2
                            int(row[6])    # g3
                            ]
                data.append(clean_row)
            except (ValueError, TypeError):
                print(f"Wrong number: {row}")
                continue
    return data      



if __name__ == "__main__":
   
    raw_data = load_clean_data('student_grades.csv')
    
    with open('student_grades_fixed.csv', 'w', newline='') as f:
        
        writer = csv.writer(f)
        
        writer.writerow(['student_id','age','study_time_hours','absences','G1','G2','G3'])
        writer.writerows(raw_data)
    