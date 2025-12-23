import pandas as pd
import numpy as np
import glob
import os

# Folder containing CSV files
folder = "Test Data/EXP 2"

# Folder and file location to save the resuting file
save_file = 'Test Data/Results/exp2.csv'
save_file_txt = 'Test Data/Results/exp2.txt'

csv_files = sorted(glob.glob(os.path.join(folder, "*.csv")))
print(f"Found {len(csv_files)} CSV files.")

# Read the first file to get coordinates and initialize sums
df = pd.read_csv(csv_files[0], sep=';')
x = df['x[pixel]'].values
y = df['y[pixel]'].values
num_points = len(x)

# Initialize arrays for sum of displacements
sum_dx = np.zeros(num_points)
sum_dy = np.zeros(num_points)

# Loop through all CSV files
for file in csv_files:
    df = pd.read_csv(file, sep=';')
    sum_dx += df['x-displacement[pixel]'].values
    sum_dy += df['y-displacement[pixel]'].values

# Compute average displacement per pixel
avg_dx = sum_dx / len(csv_files)
avg_dy = sum_dy / len(csv_files)

# Optional: convert displacement to velocity if you know delta_t between frames
delta_t = 0.001  # seconds between frames (replace with your value)
avg_vx = avg_dx / delta_t
avg_vy = avg_dy / delta_t

# Compute average velocity magnitude
avg_magnitude = np.sqrt(avg_vx**2 + avg_vy**2)

# Save results to a new CSV if desired
output_df = pd.DataFrame({
    'x[pixel]': x,
    'y[pixel]': y,
    'avg_dx[pixel]': avg_dx,
    'avg_dy[pixel]': avg_dy,
    'avg_vx[m/s]': avg_vx,
    'avg_vy[m/s]': avg_vy,
    'avg_velocity_magnitude[m/s]': avg_magnitude
})
output_df.to_csv(save_file, index=False)

exp_avg_dx = output_df.iloc[:,2].mean()
exp_avg_dy = output_df.iloc[:,3].mean()
exp_avg_vx = output_df.iloc[:,4].mean()
exp_avg_vy = output_df.iloc[:,5].mean()
exp_avg_v_magnitude = output_df.iloc[:,6].mean()

with open(save_file_txt,'w') as file:
    file.write(f'Complete Flow Feild Average displacement x, avg_dx (mm): {exp_avg_dx}\n')
    file.write(f'Complete Flow Feild Average displacement y, avg_dy (mm): {exp_avg_dy}\n')
    file.write(f'Complete Flow Feild Average velocity x, avg_vx (mm/s): {exp_avg_vx}\n')
    file.write(f'Complete Flow Feild Average velocity y, avg_vy (mm/s): {exp_avg_vy}\n')
    file.write(f'Complete Flow Feild Average velocity total magnitude, avg_v (mm/s): {exp_avg_v_magnitude}\n')

print('Average velocity CSV saved as average_velocity.csv')
