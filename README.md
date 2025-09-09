# fitness-calorie-predictor

 Project Overview
This project uses Apple Health export data to build a machine learning model that predicts **calories burned during workouts**. The goal is to personalize calorie burn estimates beyond what the watch provides, using features like duration, activity type, heart rate, body weight, and more.  

---

1. **How well can workout duration, activity type, and average heart rate predict calories burned?**  //regression
2. **Does including body weight improve prediction accuracy?**  //removing it. in our data set, weight does not change much//
3. **What’s the difference between active vs. basal energy burn across activities?**  
4. **How do time-related features (time of day, day of week) affect calorie burn patterns?**  
5. **Which factors (duration, HR, activity type, etc.) contribute most to calorie burn in the model?**  

---

- **Apple Health Export (export.xml)**  
  - Workouts (\<Workout>) → activity type, duration, start/end, source.  
  - Workout statistics (\<WorkoutStatistics>) → active energy, basal energy, heart rate.  
  - Records (\<Record>) → body weight, body temperature, other biometrics.  

---

- Parse workouts into a clean table.  
- Add workout statistics (active/basal energy, HR).  
- Merge with weight and temperature.  
- Train baseline models (Linear Regression, Random Forest).  
- Evaluate feature importance.  
