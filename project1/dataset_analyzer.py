#Data set analizer
from log_dataset import load_clean_data

def to_float_list(values):
    return [float(x) for x in values]

#Gets and return the average for each grade, ages, absences and the study hours
def averages(metrics):
        results = {}
        for i,val in metrics.items():
            
            clean_data = to_float_list(val)
            results[i] = round(sum(clean_data) / len(clean_data),2)
        return results

#Gets and return the median for each grade, ages, absences and the study hours
def median(metrics):
    
    results = {}
    for i, val in metrics.items():
        clean_data = sorted(to_float_list(val))
        n = len(clean_data)
        
        if n % 2 == 0:
            med = (clean_data[n//2-1] + clean_data[n//2]) /2
        else:
            med = clean_data[n//2]
            
        results[i] = round(med,2)
    return results

def min_max(metrics):
    results = {}
    for i,val in metrics.items():
        clean_data = to_float_list(val)
        results[i] = (min(clean_data), max(clean_data))

    return results


cleaned_list = load_clean_data('student_grades_fixed.csv')

if cleaned_list:
    # Extract columns from cleaned_list (no need to open the file again!)
    sid = [row[0] for row in cleaned_list]
    ages = [row[1] for row in cleaned_list]
    study_hours = [row[2] for row in cleaned_list]
    absences = [row[3] for row in cleaned_list]
    g1s  = [row[4] for row in cleaned_list]
    g2s  = [row[5] for row in cleaned_list]
    g3s  = [row[6] for row in cleaned_list]

    all_metrics = {
    'g1': g1s,
    'g2': g2s,
    'g3': g3s,
    'age': ages,
    'absences': absences,
    'study_hours': study_hours
}
else:
    print("No data found!")

print(f"--- Analysis Results ---")

avg = averages(all_metrics)
med = median(all_metrics)
minmax = min_max(all_metrics)

print("\nAverages:\n"+"\n".join(f"{i}: {j}"for i, j in avg.items()))
print("\nMedian:\n"+"\n".join(f"{i}: {j}"for i, j in med.items()))
print("\nMin and Max:\n"+"\n".join(f"{i}: {j}"for i, j in minmax.items()))
    
