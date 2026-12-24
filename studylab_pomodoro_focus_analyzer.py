from collections import defaultdict
def analyse(sessions):
    # sessions: (subject, start_hour, planned_min, actual_min, completed)
    focus=sum(s[3] for s in sessions); planned=sum(s[2] for s in sessions)
    by_subject=defaultdict(int); by_hour=defaultdict(int)
    for subj,hour,plan,actual,done in sessions:
        if done: by_subject[subj]+=actual; by_hour[hour]+=actual
    return {"focus_minutes":focus,"completion_pct":round(100*sum(s[4] for s in sessions)/len(sessions),1),
            "adherence_pct":round(100*focus/planned,1),"by_subject":dict(by_subject),
            "best_hour":max(by_hour,key=by_hour.get) if by_hour else None}
def main():
    data=[("Maths",7,25,25,True),("Maths",8,25,25,True),("Physics",10,25,18,False),
          ("Chemistry",17,25,25,True),("Physics",18,25,25,True),("Maths",19,50,48,True)]
    print(analyse(data))
    r=analyse(data); assert r["by_subject"]["Maths"]==98 and r["focus_minutes"]==166
    print("Self-check passed.")
if __name__=="__main__": main()
