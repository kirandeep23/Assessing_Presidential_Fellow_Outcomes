"""
Presidential Fellows Data Analysis Project

This file contains the Python visualization code
independently developed by me for the project.

The visualizations were created to examine and
communicate findings related to the Presidential
Fellows program.
"""




import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import re
from matplotlib.patches import FancyBboxPatch

def honors(data): #plot students who received honors by group in percents, ex.)of the people in Y grpup, this percentage of them received honors
    #If we found percentage of total of both groups, then N would be larger
    data=data[data['Student Cohort Description'].isin(["Fall 2016 Bachelor", "Fall 2017 Bachelor", "Fall 2018 Bachelor","Fall 2019 Bachelor", "Fall 2020 Bachelor", "Fall 2021 Bachelor","Fall 2022 Bachelor"])]
    total = data.groupby("Presidential Fellowship Description").size()
    honors_people= data[data["Outcome Honor Description"]!=0]
    honors=honors_people.groupby("Presidential Fellowship Description").size()
    percentage=honors/total*100
    percentage.index = percentage.index.map({"N": "Non-Fellows","Y": "Presidential Fellows"})
    bars=plt.bar(percentage.index,percentage.values, color=['blue','orange'])
    for bar in bars:
        height=bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2, height, f"{height:.1f}%", ha='center',va='bottom')
    plt.xlabel("Presidential Fellowship Involvement")
    plt.ylabel('Percentage of Students')
    plt.title("Students Receiving Phi Beta Kappa Honors Within Group",fontsize=14,fontweight="bold",pad=26)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2022",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.ylim(0,100)
    plt.show()

def gpa_chart(data): #grouped bar charts showing percentage of GPA by group
    # Keep Fall 2016–Fall 2022 cohorts
    data=data[data['Student Cohort Description'].isin([
        "Fall 2016 Bachelor", "Fall 2017 Bachelor",
        "Fall 2018 Bachelor", "Fall 2019 Bachelor",
        "Fall 2020 Bachelor", "Fall 2021 Bachelor",
        "Fall 2022 Bachelor"])].copy()

    # Remove students who transferred
    data=data[data["transfer out"].isna()].copy()

    #create GPA ranges
    bins=[0,2.5,3.0,3.5,3.8,3.9,4.0]
    labels=["≤ 2.50","2.51-3.00", "3.01-3.50","3.51-3.80","3.81-3.90","3.91-4.00"]

    gpa_data = data[data["Cumulative GPA"] > 0].copy() #takes out the students who did not answer
    gpa_data["GPA Range"]=pd.cut(
        gpa_data["Cumulative GPA"],
        bins=bins,
        labels=labels,
        include_lowest=True)

    counts=pd.crosstab(gpa_data["GPA Range"], gpa_data["Presidential Fellowship Description"]) #counts students in each GPA range for each group
    percentages=counts.div(counts.sum(axis=0), axis=1)*100 #convert counts to percentages
    percentages=percentages.reindex(columns=["N","Y"], fill_value=0)

    x=np.arange(len(labels))
    width=0.35 #width of each bar
    bars_N=plt.bar(x-width/2, percentages["N"], width, label="Non-Fellows") #create grouped bars
    bars_Y=plt.bar(x+width/2,percentages["Y"], width, label="Presidential Fellows")

    for bar in bars_N:
        height=bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2-0.07, height, f"{height:.1f}%", ha="center",va="bottom") #put percentages above bars
    for bar in bars_Y:
        height=bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2+0.1,height, f"{height:.1f}%",ha="center",va="bottom")

    plt.xlabel('Cumulative GPA') #labels and title
    plt.ylabel('Percentage of Students')
    plt.title('Graduation GPA Distribution Between Groups',fontsize=14,fontweight="bold",pad=26)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2022",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.xticks(x, labels)
    plt.legend(title='Presidential Fellowship')
    plt.show()



def retention(data): #plots retention rates per group

    # Keep only Fall 2016–Fall 2022 Bachelor cohorts
    cohorts = [
        "Fall 2016 Bachelor", "Fall 2017 Bachelor",
        "Fall 2018 Bachelor", "Fall 2019 Bachelor",
        "Fall 2020 Bachelor", "Fall 2021 Bachelor",
        "Fall 2022 Bachelor"
    ]

    data = data[data["Student Cohort Description"].isin(cohorts)].copy()

    total = data.groupby("Presidential Fellowship Description").size()

    # Count students who did not transfer (blank transfer status)
    retained = data[data["transfer out"].isna()].groupby("Presidential Fellowship Description").size()

    retention_rate = (retained / total * 100).reindex(["N", "Y"], fill_value=0)

    retention_rate.index = retention_rate.index.map({ "N": "Non-Fellows", "Y": "Presidential Fellows"})

    bars = plt.bar(retention_rate.index,retention_rate.values,color=["#078DB5", "#F47721"])

    plt.title("Retention Rate by Fellowship Status",
              fontsize=14, fontweight="bold", pad=26)
    plt.text(
        0.5, 1.02, "Cohorts Fall 2016 to Fall 2022",
        transform=plt.gca().transAxes,
        ha="center", va="bottom", fontsize=9, color="gray")
    plt.ylabel("Retention Rate (%)")
    plt.ylim(0, 100)

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1, f"{height:.1f}%",
            ha="center", va="bottom")

    plt.tight_layout()
    plt.show()





def outcome_chart(data):
    data['Outcome Status']=data['Outcome Status'].fillna("No response") #replace blanks with no response
    counts=pd.crosstab(data['Outcome Status'], data['Presidential Fellowship Description'])
    percentages=counts.div(counts.sum(axis=0),axis=1)*100 #convert counts to percentages
    x=np.arange(len(percentages.index))
    width=0.35
    bars_N=plt.bar(x-width/2, percentages['N'], width, label='Non-Fellows') #create bar charts
    bars_Y=plt.bar(x+width/2,percentages['Y'], width, label='Presidential Fellows')
    for bar in bars_N: # Add percentages above bars
        height = bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2-0.07, height-.5, f"{height:.1f}%", ha="center", va="bottom", fontsize=8)
    for bar in bars_Y:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2+.09, height, f"{height:.1f}%", ha="center", va="bottom", fontsize=8)
    plt.xlabel('Outcome Status')
    plt.ylabel('Percentage of Students')
    plt.title('Outcome Status by Group',fontsize=14,fontweight="bold",pad=26)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2024",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.ylim(0,100)
    plt.xticks(x, percentages.index, rotation=45, ha='right', fontsize=8)
    plt.legend(title='Presidential Fellowship')
    plt.tight_layout()
    plt.show()

def outcome_chart2(data): #with no response taken out
    data = data[data['Outcome Status'].notna()].copy() #omits blanks
    counts=pd.crosstab(data['Outcome Status'], data['Presidential Fellowship Description'])
    percentages=counts.div(counts.sum(axis=0),axis=1)*100 #convert counts to percentages
    x=np.arange(len(percentages.index))
    width=0.35
    bars_N=plt.bar(x-width/2, percentages['N'], width, label='Non-Fellows') #create bar charts
    bars_Y=plt.bar(x+width/2,percentages['Y'], width, label='Presidential Fellows')
    for bar in bars_N: # Add percentages above bars
        height = bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2-0.07, height-.5, f"{height:.1f}%", ha="center", va="bottom", fontsize=8)
    for bar in bars_Y:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2+.09, height, f"{height:.1f}%", ha="center", va="bottom", fontsize=8)
    plt.xlabel('Outcome Status')
    plt.ylabel('Percentage of Students')
    plt.title('Outcome Status by Group',fontsize=14,fontweight="bold",pad=26)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2022",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.xticks(x, percentages.index, rotation=45, ha='right', fontsize=8)
    plt.legend(title='Presidential Fellowship')
    plt.tight_layout()
    plt.show()

def outcome_summary(data):
    outcome_data = data[data["Outcome Status"].notna()].copy()     # Remove students with no reported outcome
    groups = ["N", "Y"]
    group_names = ["Non-Fellows", "Presidential Fellows"]
    color_map = {"Employed": "#075985","Continuing Education": "#F47721","Seeking employment / In transition": "#2CA02C","Planning Continuing Education": "#E32636","Military Service": "#9467BD","Service / Volunteer": "#8C564B","Not Seeking Employment/Education": "#E754B6"}
    outcome_order = outcome_data["Outcome Status"].value_counts().index.tolist()
    fig, axes = plt.subplots(1, 2, figsize=(13, 7))
    for i, group in enumerate(groups):
        group_data = outcome_data[outcome_data["Presidential Fellowship Description"] == group]
        counts = group_data["Outcome Status"].value_counts()
        counts = counts.reindex(outcome_order, fill_value=0)
        pie_colors = [color_map.get(outcome, "#808080")for outcome in counts.index]   # Create doughnut chart without automatic percentage labels
        wedges, _ = axes[i].pie(counts.values,labels=None,colors=pie_colors,startangle=90,counterclock=False,wedgeprops={ "width": 0.38, "edgecolor": "white", "linewidth": 1.5 })
        axes[i].set_title(group_names[i],fontsize=14,fontweight="bold",pad=15)
        axes[i].set_aspect("equal")
        labeled_outcomes = [ "Employed", "Continuing Education", "Seeking employment / In transition"]# Add percentage + outcome labels for blue, orange, and green only
        total_respondents = counts.sum()
        for wedge, outcome, count in zip(wedges, counts.index, counts.values):
            if outcome not in labeled_outcomes:
                continue
            percentage = count / total_respondents * 100
            angle = (wedge.theta1 + wedge.theta2) / 2
            angle_rad = np.deg2rad(angle)
            x = np.cos(angle_rad)
            y = np.sin(angle_rad)
            if outcome == "Employed":            # Position labels outside the doughnut
                xytext = (1.28, -0.80)
                ha = "left"
            elif outcome == "Continuing Education":
                xytext = (-1.28, 0.05)
                ha = "right"
            else:
                xytext = (-0.85, 1.18)
                ha = "center"
            axes[i].annotate(f"{percentage:.1f}% {outcome}",xy=(x * 0.92, y * 0.92),xytext=xytext,textcoords="data",ha=ha,va="center",fontsize=9,fontweight="bold",arrowprops={ "arrowstyle": "-", "color": "gray", "lw": 0.9},annotation_clip=False)
    from matplotlib.patches import Patch    # Shared legend for all outcome categories
    legend_handles = [Patch(facecolor=color_map.get(outcome, "#808080"),label=outcome) for outcome in outcome_order]
    fig.legend(handles=legend_handles,loc="lower center",ncol=3,bbox_to_anchor=(0.5, 0.01),title="Reported Outcome",fontsize=9)
    fig.suptitle("Reported Outcome Nine Months After Graduation",fontsize=16,fontweight="bold")
    fig.text(0.5, 0.92,"Cohorts Fall 2016 to Fall 2022; Excludes Students With Missing Outcome Status",ha="center",va="center",fontsize=9,color="gray")
    plt.tight_layout(rect=[0, 0.16, 1, 0.92])   
    plt.show()
     


def outcome_response_rate(data):
    groups = ["N", "Y"]
    group_names = ["Non-Fellows", "Presidential Fellows"]
    colors = ["#078DB5", "#F47721"]
    fig, ax = plt.subplots(figsize=(5, 6))
    for i, group in enumerate(groups):
        group_data = data[data["Presidential Fellowship Description"] == group]
        total = len(group_data)
        responded = group_data["Outcome Status"].notna().sum()
        response_rate = responded / total * 100 if total > 0 else 0
        y_position = 1 - i * 1.5         # Stack the smaller circles vertically
        circle = plt.Circle((0, y_position),0.42,color=colors[i])
        ax.add_patch(circle)
        ax.text( 0, y_position + 0.07, f"{response_rate:.1f}%", ha="center", va="center", fontsize=17, fontweight="bold", color="white") # Percentage inside the circle
        ax.text( 0, y_position - 0.15, "Response Rate", ha="center", va="center", fontsize=8, color="white")
        ax.text(0, y_position - 0.55,group_names[i],ha="center", va="center", fontsize=10, fontweight="bold")  # Group name under each circle
    ax.set_title( "Outcome Response Rate", fontsize=14, fontweight="bold", pad=26)
    ax.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2022",transform=ax.transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    ax.set_xlim(-0.7, .7)
    ax.set_ylim(-1, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    plt.show()

    
def salary_chart(data):
    salary_data=data[data['Salary Range'].notna()] #removes those who did not report a salary
    counts=pd.crosstab(salary_data['Salary Range'], salary_data['Presidential Fellowship Description'])
    percentages=counts.div(counts.sum(axis=0),axis=1)*100 #convert counts to percentages
    salary_order = sorted(salary_data["Salary Range"].unique(),key=lambda s: (0 if "less than" in s.lower() else 1,int(re.search(r"\d[\d,]*",s).group().replace(",",""))))
    percentages = percentages.reindex(salary_order)
    x=np.arange(len(percentages.index))
    width=0.35
    bars_N = plt.bar(x-width/2, percentages["N"], width, label="Non-Fellows" ) #create bars
    bars_Y = plt.bar( x + width/2, percentages["Y"], width, label="Presidential Fellows" )
    for bar in bars_N: #add percentages
        height = bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2-0.1, height-.08, f"{height:.1f}%", ha="center", va="bottom")
    for bar in bars_Y:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2 + 0.17, height-.05, f"{height:.1f}%",ha="center", va="bottom")
    plt.xlabel("Salary Range")
    plt.ylabel("Percentage of Students")
    plt.title("Salary Distribution by Group",fontsize=14,fontweight="bold",pad=26)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2024",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.xticks(x, percentages.index, rotation=45, ha="right")
    plt.legend(title="Presidential Fellowship")
    plt.tight_layout()
    plt.show()



def bonus(data):
    bonus_yes=data[data['Bonus']=='Yes'].groupby('Presidential Fellowship Description').size()
    total=data.groupby('Presidential Fellowship Description').size()
    bonus_percent=bonus_yes/total*100
    bonus_percent = bonus_percent.reindex(["N", "Y"],fill_value=0)
    bars=plt.bar(bonus_percent.index, bonus_percent.values, color=['blue', 'orange']) #create bars
    for bar in bars:
        height=bar.get_height()
        plt.text(bar.get_x()+bar.get_width()/2,height,f"{height:.1f}%",ha='center',va='bottom')
    plt.xlabel('Presidential Fellowship')
    plt.ylabel('Percentage of Students')
    plt.title('Students Receiving Bonus by Presidential Fellowship Involvement')
    plt.ylim(0,max(bonus_percent.values)+10)
    plt.show()

def honors_thesis(data): #counts number of students who did na honor's thesis by group
    thesis_yes=data[data["Honor's Thesis"]==1].groupby('Presidential Fellowship Description').size()
    total=data.groupby("Presidential Fellowship Description").size()
    # Calculate percentage who did an honors thesis
    thesis_percent = (thesis_yes/total* 100).reindex(["N", "Y"],fill_value=0)
    # Create bars
    bars = plt.bar(thesis_percent.index,thesis_percent.values,color=["blue", "orange"])
    plt.xticks(["N", "Y"], ["Non-Fellows", "Presidential Fellows"])
    # Add percentages above bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,height,f"{height:.1f}%",ha="center",va="bottom")
    plt.xlabel("Presidential Fellowship")
    plt.ylabel("Percentage of Students")
    plt.title("Students Completing an Honors Thesis by Group",fontsize=14,fontweight="bold",pad=28)
    plt.text(0.5, 1.02,"Cohorts Fall 2016 to Fall 2024",transform=plt.gca().transAxes,ha="center",va="bottom",fontsize=9,color="gray")
    plt.show()

def honors_thesis_pie(data):
    data=data[data['Student Cohort Description'].isin(["Fall 2016 Bachelor", "Fall 2017 Bachelor", "Fall 2018 Bachelor","Fall 2019 Bachelor", "Fall 2020 Bachelor", "Fall 2021 Bachelor","Fall 2022 Bachelor"])]
    groups = ["N", "Y"]
    group_names = ["Non-Fellows", "Presidential Fellows"]
    colors = ["#078DB5", "#F47721"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 6))
    percentages = []
    for i, group in enumerate(groups):        # Only use students with recorded thesis data
        group_data = data[(data["Presidential Fellowship Description"] == group)& (data["Honor's Thesis"].isin([0, 1]))]
        total = len(group_data)
        thesis_yes = (group_data["Honor's Thesis"] == 1).sum()
        percentage = thesis_yes / total * 100 if total > 0 else 0
        percentages.append(percentage)
        axes[i].pie([percentage, 100 - percentage],colors=[colors[i], "#D9D9D9"],startangle=90,counterclock=False,wedgeprops={"width": 0.28, "edgecolor": "white"})  # Pie chart: completed vs. did not complete
        axes[i].text(0, 0,f"{percentage:.0f}%",ha="center",va="center",fontsize=23,fontweight="bold",color=colors[i])   # Percentage inside the center
        axes[i].set_title(group_names[i],fontsize=12,fontweight="bold",pad=15)
    fig.suptitle("Honors Thesis Completion by Fellowship Status",fontsize=16,fontweight="bold",y=0.97) # Overall title
    fig.text(0.5, 0.92,"Cohorts Fall 2016 to Fall 2022",ha="center",va="center",fontsize=9,color="gray")
    from matplotlib.patches import Patch
    legend_items = [Patch(facecolor="#078DB5", label="Non-Fellows — completed"),Patch(facecolor="#F47721", label="Presidential Fellows — completed"),Patch(facecolor="#D9D9D9", label="Did not complete a thesis")]  # Shared legend
    fig.legend(handles=legend_items,loc="lower center",ncol=1,frameon=False,bbox_to_anchor=(0.5, 0.01))  # Comparison at the bottom
    fig.text(0.5, 0.17,f"Presidential Fellows: approximately "f"{percentages[1] / percentages[0]:.1f}x the completion rate",ha="center",fontsize=12,fontweight="bold")
    plt.tight_layout(rect=[0, 0.25, 1, 0.88])
    plt.show()

def gpa_trends(data): #creates line charts of Presidential fellows and nonfellows to analyze GPA trends over time
    bins = [0, 2.5, 3.0, 3.5, 3.8, 3.9, 4.0]
    labels = ["≤ 2.50","2.51-3.00","3.01-3.50","3.51-3.80","3.81-3.90","3.91-4.00"]
    # Get the year from Student Cohort Description
    data["Year"] = pd.to_numeric(data["Student Cohort Description"].str.extract(r"(20\d{2})")[0])
    # Remove students who don't have a GPA
    gpa_data = data[data["Cumulative GPA"] > 0].copy()
    # Put each GPA into a range
    gpa_data["GPA Range"] = pd.cut(gpa_data["Cumulative GPA"],bins=bins,labels=labels,include_lowest=True)
    # Y STUDENTS
    y_data = gpa_data[gpa_data["Presidential Fellowship Description"] == "Y"]
    y_counts = pd.crosstab(y_data["Year"],y_data["GPA Range"])
    y_percentages = y_counts.div(y_counts.sum(axis=1),axis=0) * 100
    y_percentages = y_percentages.reindex(columns=labels,fill_value=0)
    # N STUDENTS
    n_data = gpa_data[gpa_data["Presidential Fellowship Description"] == "N"]
    n_counts = pd.crosstab(n_data["Year"],n_data["GPA Range"])
    n_percentages = n_counts.div(n_counts.sum(axis=1),axis=0) * 100
    n_percentages = n_percentages.reindex(columns=labels,fill_value=0)
    for gpa_range in labels:
        plt.figure(figsize=(9, 5))
        plt.plot(y_percentages.index,y_percentages[gpa_range],marker="o",label="Presidential Fellows (Y)", color='orange')
        plt.plot(n_percentages.index,n_percentages[gpa_range],marker="o",label="Non-Fellows (N)", color='blue')
        plt.xlabel("Cohort Year")
        plt.ylabel("Percentage of Students")
        plt.title(f"GPA Distribution: {gpa_range}")
        plt.xticks(range(2016, 2025))
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

def salary_trends(data):#creates line charts comparing salary over time for pres fellow involvement
    # Get year from Student Cohort Description
    data["Year"] = pd.to_numeric(data["Student Cohort Description"].str.extract(r"(20\d{2})")[0])
    # Remove students who did not report a salary
    salary_data = data[data["Salary Range"].notna()].copy()
    salary_data = salary_data[salary_data["Year"] <= 2022].copy()
    # Count each salary range within each year and fellowship group
    counts = pd.crosstab([salary_data["Year"], salary_data["Presidential Fellowship Description"]],salary_data["Salary Range"])
    # Convert counts to percentages within each year/group
    percentages = counts.div(counts.sum(axis=1),axis=0) * 100
    # Separate Y and N
    y_percentages = percentages.xs("Y",level="Presidential Fellowship Description")
    n_percentages = percentages.xs("N",level="Presidential Fellowship Description")
    # Get salary ranges
    salary_ranges = salary_data["Salary Range"].unique()
    # Make sure both have all salary ranges
    y_percentages = y_percentages.reindex(columns=salary_ranges,fill_value=0)
    n_percentages = n_percentages.reindex(columns=salary_ranges,fill_value=0)
    # Create one graph for each salary range
    for salary_range in salary_ranges:
        plt.figure(figsize=(9, 5))
        plt.plot(y_percentages.index,y_percentages[salary_range],marker="o",label="Presidential Fellows (Y)",color="orange")
        plt.plot(n_percentages.index,n_percentages[salary_range],marker="o",label="Non-Fellows (N)",color="blue")
        plt.xlabel("Cohort Year")
        plt.ylabel("Percentage of Students")
        plt.title(f"Salary Distribution: {salary_range}")
        plt.xticks(range(2016, 2023))
        plt.xlim(2015.5, 2022.5)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        
def outcome_trends(data):#creates line charts for outcomes over time for pres fellow involvement
    # Get year from Student Cohort Description
    data["Year"] = pd.to_numeric(data["Student Cohort Description"].str.extract(r"(20\d{2})")[0])
    # Remove students with no Outcome Status
    outcome_data = data[data["Outcome Status"].notna()].copy()
    # Count each outcome within each year and fellowship group
    counts = pd.crosstab([outcome_data["Year"], outcome_data["Presidential Fellowship Description"]],outcome_data["Outcome Status"])
    # Convert counts to percentages within each year/group
    percentages = counts.div(counts.sum(axis=1),axis=0) * 100
    percentages = percentages.loc[percentages.index.get_level_values("Year") <= 2022]
    # Separate Y and N
    y_percentages = percentages.xs( "Y",level="Presidential Fellowship Description")
    n_percentages = percentages.xs("N",level="Presidential Fellowship Description")
    # Get the outcome categories
    outcomes = outcome_data["Outcome Status"].unique()
    # Make sure both have all outcome categories
    y_percentages = y_percentages.reindex(columns=outcomes,fill_value=0)
    n_percentages = n_percentages.reindex(columns=outcomes,fill_value=0)
    # Create one graph for each outcome
    for outcome in outcomes:
        plt.figure(figsize=(9, 5))
        plt.plot(y_percentages.index,y_percentages[outcome],marker="o",label="Presidential Fellows (Y)",color="orange")
        plt.plot(n_percentages.index,n_percentages[outcome],marker="o",label="Non-Fellows (N)",color="blue")
        plt.xlabel("Cohort Year")
        plt.ylabel("Percentage of Students")
        plt.title(f"Outcome Status: {outcome}")
        plt.xlim(2015.5, 2022.5)
        plt.xticks(range(2016, 2023))
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

def graduation_trends(data):#line chart of graduation rates over the years between pres fellow involvement
    # Get graduation year from Graduation Date
    data["Graduation Year"] = data["Graduation Date"].dt.year
    # Remove students with no graduation date
    graduation_data = data[data["Graduation Year"].notna()].copy()
    # Count graduates in each year, separated by fellowship group
    counts = pd.crosstab(graduation_data["Graduation Year"],graduation_data["Presidential Fellowship Description"])
    # Make sure both N and Y columns exist
    counts = counts.reindex(columns=["N", "Y"], fill_value=0)
    # Create graph
    plt.figure(figsize=(9, 5))
    plt.plot(counts.index,counts["Y"],marker="o",label="Presidential Fellows (Y)",color="orange")
    plt.plot(counts.index,counts["N"],marker="o",label="Non-Fellows (N)",color="blue")
    plt.xlabel("Graduation Year")
    plt.ylabel("Number of Students")
    plt.title("Number of Graduates by Year and Presidential Fellowship")
    plt.xticks(range(2020, 2028))
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def retention_trends(data):
    # Get year from Student Cohort Description
    data["Year"] = pd.to_numeric(data["Student Cohort Description"].str.extract(r"(20\d{2})")[0])
    # Remove students who did not answer the transfer question
    retention_data = data[data["transfer out"] != 0].copy()
    # Total students with a known transfer outcome
    total = retention_data.groupby( ["Year", "Presidential Fellowship Description"]).size()
    # Students who did NOT transfer out
    retained = retention_data[retention_data["transfer out"].isna()].groupby( ["Year", "Presidential Fellowship Description"]).size()
    # Calculate retention percentage
    retention_rate = (retained / total * 100).fillna(0)
    # Convert to a table with N and Y as columns
    retention_rate = retention_rate.unstack("Presidential Fellowship Description")
    # Make sure both columns exist
    retention_rate = retention_rate.reindex(columns=["N", "Y"], fill_value=0)
    # Create graph
    plt.figure(figsize=(9, 5))
    plt.plot(retention_rate.index,retention_rate["Y"],marker="o",label="Presidential Fellows (Y)",color="orange")
    plt.plot(retention_rate.index,retention_rate["N"],marker="o",label="Non-Fellows (N)",color="blue")
    plt.xlabel("Cohort Year")
    plt.ylabel("Retention Rate (%)")
    plt.title("Retention Rate by Year and Presidential Fellowship")
    plt.xticks(range(2016, 2025))
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def main():
    data=pd.read_excel("DCDS_Pres_Fund.xlsx") #read data
    honors(data)
    gpa_chart(data)
    retention(data)
    #outcome_chart(data)
    #outcome_chart2(data)
    #outcome_summary(data)
    outcome_response_rate(data)
    #salary_chart(data)
    #bonus(data)
    #honors_thesis(data)
    honors_thesis_pie(data)
    #gpa_trends(data)
    #salary_trends(data)
    #outcome_trends(data)
    #graduation_trends(data)
    #retention_trends(data)

main()
    
