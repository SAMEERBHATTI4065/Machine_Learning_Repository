                                                    #    VERY IMPORTAT

# 2️⃣ Relationship check karne ke tareeqe

# Ab maan lo target column returned hai (0 = not returned, 1 = returned). Tum ye check karna chahte ho ke kaunse features ispe asar dalte hain.

# ✔ Categorical vs Target

# payment_method, customer_gender, city, category, is_member, prescription_required → ye categorical features hain.

# Inka relationship target ke sath Chi-Square test ya Cramér’s V se check karte hain.

# ✔ Numerical vs Target

# price, quantity, discount_pct, margin, customer_age → numeric hain.

# Inka relationship target ke sath correlation (point biserial correlation), boxplots, ANOVA se check karte hain.

# ✔ Numerical vs Numerical (Regression ke case me)

# Agar target numeric hai (jaise margin) to normal Pearson correlation, heatmap lagate hain.




# 🔹 Python Code for Linear Regression (Step by Step)

#                                         3️⃣ Linear Regression

# Ye tab use hoti hai jab target numeric ho (continuous values).

# Example: Predicting house price, student marks, salary etc.


# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression

# # 1. Example Dataset
# data = {'Hours': [1, 2, 3, 4, 5],
#         'Marks': [2, 4, 5, 4, 5]}
# df = pd.DataFrame(data)

# # 2. Features and Target
# X = df[['Hours']]
# y = df['Marks']

# # 3. Train Model
# model = LinearRegression()
# model.fit(X, y)

# # 4. Slope and Intercept
# a = model.intercept_
# b = model.coef_[0]
# print("Intercept (a):", a)
# print("Slope (b):", b)

# # 5. Prediction for 6 hours
# x_new = [[6]]
# y_pred_new = model.predict(x_new)[0]
# print("Predicted marks for 6 hours study:", y_pred_new)

# # 6. Plot Graph
# plt.scatter(X, y, color='blue', label="Actual Data Points")         # actual data
# plt.plot(X, model.predict(X), color='red', label="Best Fit Line")  # regression line

# # Highlight predicted point for 6 hours
# plt.scatter(6, y_pred_new, color='green', s=100, marker='X', label="Prediction (6 hrs)")

# plt.xlabel("Hours Studied")
# plt.ylabel("Marks")
# plt.title("Linear Regression with Prediction Point")
# plt.legend()
# plt.grid(True)
# plt.show()







# MEAN SQUARED ERROR
# from sklearn.metrics import mean_squared_error

# # Actual aur Predicted values
# y_actual = [3, 5, 7, 9]
# y_pred = [2.5, 5.3, 6.8, 10]

# mse = mean_squared_error(y_actual, y_pred)
# print("Mean Squared Error:", mse)





# MEAN ABSOLUTE ERROR
# from sklearn.metrics import mean_absolute_error

# # Example data
# actual = [100, 200, 150, 300]
# predicted = [90, 220, 140, 310]

# mae = mean_absolute_error(actual, predicted)
# print("Mean Absolute Error:", mae)












# LINEAR  +  RIDGE   +   LASSO  REGRESSION

# basically y complex data m use hota ha dono jab data bht zida complex ho to ham 
# linear regression ko overfitting se bachany k liya ridge aur lasso regression use karte
# ha 
# lasso m ham feature ko y to bilkul remove kar deta ha y phr usko 0 ka qareeb le jaty ha 
# aur ridge m ham feture ko shrink karte ha ta k vo overfitting vali value line k qareebaa sky




# import numpy as np
# import matplotlib.pyplot as plt
# import pandas as pd
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.linear_model import LinearRegression, Ridge, Lasso
# from sklearn.metrics import mean_squared_error
# from sklearn.model_selection import train_test_split

# # 1️⃣ Complex Non-linear Dataset
# np.random.seed(42)
# X = np.linspace(0, 10, 100).reshape(-1, 1)
# y = 2 * np.sin(X).ravel() + np.random.randn(100) * 0.5

# # 2️⃣ Polynomial Transformation (degree 5 for more complexity)
# poly = PolynomialFeatures(degree=5)
# X_poly = poly.fit_transform(X)

# # 3️⃣ Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(X_poly, y, test_size=0.2, random_state=42)

# # 4️⃣ Linear Regression
# linear_model = LinearRegression()
# linear_model.fit(X_train, y_train)
# y_pred_linear = linear_model.predict(X_poly)

# # 5️⃣ Ridge Regression
# ridge_model = Ridge(alpha=10)
# ridge_model.fit(X_train, y_train)
# y_pred_ridge = ridge_model.predict(X_poly)

# # 6️⃣ Lasso Regression
# lasso_model = Lasso(alpha=0.01, max_iter=10000)
# lasso_model.fit(X_train, y_train)
# y_pred_lasso = lasso_model.predict(X_poly)

# # 7️⃣ Evaluation
# print("Linear Regression MSE:", mean_squared_error(y_test, linear_model.predict(X_test)))
# print("Ridge Regression MSE:", mean_squared_error(y_test, ridge_model.predict(X_test)))
# print("Lasso Regression MSE:", mean_squared_error(y_test, lasso_model.predict(X_test)))

# # 8️⃣ Plot Results
# plt.scatter(X, y, color="blue", alpha=0.5, label="Data Points")
# plt.plot(X, y_pred_linear, color="green", label="Linear Regression (Overfit)")
# plt.plot(X, y_pred_ridge, color="red", label="Ridge Regression")
# plt.plot(X, y_pred_lasso, color="orange", label="Lasso Regression")
# plt.xlabel("X")
# plt.ylabel("y")
# plt.legend()
# plt.show()













# it is the combination of ridge and lasso means in it both things are included 
# feature selecion or zero and feature shrinking according to the feature importance 



# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.linear_model import ElasticNet

# # Example dataset
# data = {
#     "Hours_Study": [2, 4, 6, 8, 10],
#     "Sleep_Hours": [8, 7, 6, 5, 5],
#     "TV_Hours": [5, 4, 8, 2, 1],
#     "IQ": [90, 92, 91, 95, 97],
#     "Marks": [50, 60, 55, 80, 90]
# }
# df = pd.DataFrame(data)

# # Features (X) and Target (y)
# X = df.drop("Marks", axis=1)
# y = df["Marks"]

# # Elastic Net Model
# model = ElasticNet(alpha=1.0, l1_ratio=0.5, random_state=42)
# model.fit(X, y)

# # Results
# print("Intercept (β0):", model.intercept_)
# print("Coefficients (β):")
# for feat, coef in zip(X.columns, model.coef_):
#     print(f"{feat}: {coef}")

# # --- Graph (Bar chart of coefficients) ---
# plt.figure(figsize=(7,5))
# plt.bar(X.columns, model.coef_, color="teal")
# plt.axhline(0, color="black", linewidth=0.8, linestyle="--")
# plt.title("Elastic Net Coefficients")
# plt.ylabel("Coefficient Value")
# plt.xlabel("Features")
# plt.show()



















# NAIVE BYES THEOREM


# jab apko predict karnaa hoo  naive bayes m to apko target choose karna hoga dependent feature
# aur baqi rehenge independent feature 


# 1️⃣ Naive Bayes

# Ye tab best hai jab saare features categorical hon (jaise gender = Male/Female, color = Red/Blue/Green, city = Lahore/Karachi etc.)
# Target bhi mostly categorical hota hai (Yes/No, Spam/Not Spam).
# Isme probability ke hisaab se decision hota hai.



# axha isma GussianNb use hua ha y tab use hbota ha jab x m hamre pass
# numeric aur categorical dono feture hoo


# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns 
# from sklearn.preprocessing import OrdinalEncoder
# data = pd.read_csv("cleaned_pharmacy_sales.csv")
# # sns.kdeplot(data["price"])#its help to find whether the dataset is need to transform or not means if plot folows bell sape then the data is correct if not follow we need it to transform


# sns.scatterplot(x="price", y="total_amount", data=data, hue="customer_gender")# its not important to erite in nave byes but it helps me in understanding the plot
# plt.show()
# # data["customer_age"] = data["customer_age"].map({"Male": 1, "Female": 0})#it is used to convert target category column into numeric because naive byes always understand numeric values .in this case we dont need it because our dependent/taget is already in 0,1 form  means numeric


# # Encode categorical features
# encoder = OrdinalEncoder()
# x = encoder.fit_transform(data[['category','brand']])  # Now x is numeric
# y = data['returned']  # Already numeric (0/1)

# from sklearn.model_selection import train_test_split
# x_train,x_test,y_train,y_test=train_test_split(x , y , test_size=0.2 , random_state=0)
# from sklearn.naive_bayes import GaussianNB,BernoulliNB,MultinomialNB,CategoricalNB
# gsn=GaussianNB()
# gsn.fit(x_train,y_train)

# y_pred=gsn.predict(x_test)
# # Accuracy check
# print("Predictions:", y_pred)
# print("Actual:", y_test.values)
# from sklearn.metrics import accuracy_score
# print(gsn.score(x_test,y_test))
# print(gsn.score(x_train,y_train))
# print("Accuracy:", accuracy_score(y_test,y_pred))













#                                     ENCODED RELATED INFORMATION 

# (A) Ordered Categories (Ordinal Data)
# Yani jo categories naturally ek order me hoti hain.
# Example:
# Size: Small < Medium < Large
# Education: High School < Bachelor < Master < PhD
# Ratings: 1 star < 2 stars < 3 stars
# Encoder:
# ✅ Hamesha Ordinal Encoder use karo (chahe classes 10 ho ya 10,000).
# ❌ Label Encoder nahi, kyunke wo order guarantee nahi karta (sirf alphabetically number assign karega).



# (B) Unordered Categories (Nominal Data)
# Jo categories me koi order nahi hota.
# Example:
# City: Karachi, Lahore, Islamabad
# Brand: Nike, Adidas, Puma
# Color: Red, Blue, Green
# Isme do case bante hain:
# Case 1: Classes kam hain (Low Cardinality)
# Example: Colors → 5 classes
# Encoder: ✅ One-Hot Encoding (best choice)
# Reason: Model ko har category ka alag column milta hai, koi order assume nahi hota.
# Case 2: Classes bahut zyada hain (High Cardinality)
# Example: 10,000 Brands
# One-Hot Encoding se 10,000 columns ban jayenge → memory heavy aur slow.
# Encoder: ✅ Label Encoding + tree-based models (Decision Tree, Random Forest, XGBoost)
# Reason: Label encoding memory efficient hoti hai, aur tree-based models order assume nahi karte (safe hai).












