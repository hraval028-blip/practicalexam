
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class ExpenseTracker:
    def __init__(self, csv_file='medical_insurance.csv'):
        self.csv_file = csv_file
        try:
            self.df = pd.read_csv("medical_insurance.csv")
        except FileNotFoundError:
            self.df = pd.DataFrame(columns=['Date', 'Amount', 'Category', 'Description'])
    
    def add_expense(self, date, amount, category, description):
        
        if amount <= 0 or not category:
            print("Invalid expense entry. Check amount and category.")
            return
        new_entry = {
            'Date': date,
            'Amount': amount,
            'Category': category,
            'Description': description
        }
        self.df = pd.concat([self.df, pd.DataFrame([new_entry])], ignore_index=True)

        self.save()
        print("Expense added.")

    def save(self):
        self.df.to_csv(self.csv_file, index=False)
    
    def get_summary(self):
        total = self.df['Amount'].sum()
        average = self.df['Amount'].mean()
        by_category = self.df.groupby('Category')['Amount'].sum()
        summary = {
            'Total': total,
            'Average': average,
            'CategoryWise': by_category.to_dict()
        }
        print("Summary:", summary)
        return summary
    
    def filter_expenses(self, category=None, date_range=None, amount_range=None):
        df_filtered = self.df
        if category:
            df_filtered = df_filtered[df_filtered['Category'] == category]
        if date_range:
            df_filtered = df_filtered[
                (df_filtered['Date'] >= date_range[0]) &
                (df_filtered['Date'] <= date_range[1])
            ]
        if amount_range:
            df_filtered = df_filtered[
                (df_filtered['Amount'] >= amount_range[0]) &
                (df_filtered['Amount'] <= amount_range[1])
            ]
        print(df_filtered)
        return df_filtered

    def generate_report(self):
        summary = self.get_summary()
        print("Generating report:")
        print("Total Expenses: ", summary['Total'])
        print("Average Expense: ", summary['Average'])
        print("Expenses by Category: ")
        for cat, amt in summary['CategoryWise'].items():
            print(f"{cat}: {amt}")
    
    
    def plot_bar_chart(self):
        plt.figure(figsize=(8,6))
        sns.barplot(x='Category', y='Amount', data=self.df, estimator=sum, ci=None)
        plt.title('Total Expenses by Category')
        plt.xlabel('Category')
        plt.ylabel('Total Amount')
        plt.show()
    
    def plot_line_graph(self):
        plt.figure(figsize=(8,6))
        df_time = self.df.copy()
        df_time['Date'] = pd.to_datetime(df_time['Date'])
        df_time = df_time.groupby('Date')['Amount'].sum().reset_index()
        sns.lineplot(x='Date', y='Amount', data=df_time)
        plt.title('Spending Trends Over Time')
        plt.xlabel('Date')
        plt.ylabel('Amount')
        plt.show()
    
    def plot_pie_chart(self):
        plt.figure(figsize=(7,7))
        pie_data = self.df.groupby('Category')['Amount'].sum()
        pie_data.plot.pie(autopct='%1.1f%%')
        plt.title('Proportional Spending by Category')
        plt.ylabel('')
        plt.show()
    
    def plot_histogram(self):
        plt.figure(figsize=(8,6))
        sns.histplot(self.df['Amount'], bins=10, kde=True)
        plt.title('Frequency of Expense Amounts')
        plt.xlabel('Amount')
        plt.ylabel('Frequency')
        plt.show()


if __name__ == "__main__":
    et = ExpenseTracker('expenses.csv')
    
    
    et.add_expense('2025-10-01', 50, 'Food', 'Lunch')
    et.add_expense('2025-10-02', 200, 'Transport', 'Taxi')
    et.add_expense('2025-10-03', 125, 'Entertainment', 'Movie')
    et.add_expense('2025-10-04', 80, 'Utilities', 'Electricity bill')
    
    
    et.get_summary()
    et.filter_expenses(category='Food')
    et.generate_report()
    
    
    et.plot_bar_chart()
    et.plot_line_graph()
    et.plot_pie_chart()
    et.plot_histogram()
