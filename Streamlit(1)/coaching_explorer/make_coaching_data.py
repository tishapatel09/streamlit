import pandas as pd
import numpy as np

np.random.seed(42)

# Student IDs
student_id = [f"S{i:03d}" for i in range(1, 151)]

# Batch
batch = np.random.choice(
    ["Morning", "Evening", "Weekend"],
    150
)

# Subject
subject = np.random.choice(
    ["Maths", "Science", "English"],
    150
)

# Marks
marks = np.random.normal(62, 15, 150)
marks = marks.clip(0, 100).astype(int)

# Attendance
attendance_pct = np.random.randint(50, 101, 150)

# Fees paid
fees_paid = np.random.choice(
    ["Yes", "No"],
    150,
    p=[0.8, 0.2]
)

# Create DataFrame
df = pd.DataFrame({
    "student_id": student_id,
    "batch": batch,
    "subject": subject,
    "marks": marks,
    "attendance_pct": attendance_pct,
    "fees_paid": fees_paid
})

# Save CSV
df.to_csv("coaching_marks.csv", index=False)

print("Coaching dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)