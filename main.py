from langchain_file import chain
from upload_report import upload_pdf
from get_report import get_json_report
from get_text import extract_text
from print_rec import print_recommendation
from save_rec import save_recommemdation

def main():
    print("AI Assistant for website performance optimization recommendation ===>")
    while True:
        pdf_path=upload_pdf()
        report_data=extract_text(pdf_path)
        if report_data is None:
            print("Error occured... Couldnt generate the report. Please check if the entered link is correct.")
        ai_recommendations=chain.invoke({"performance_report": report_data})
        ai_recommendations_dict=ai_recommendations.model_dump()
        print("AI assistant says: \n")
        i=1
        for rec in ai_recommendations_dict["recommendations"]:
            print_recommendation(i, rec)
            i+=1
        # print(ai_recommendations.model_dump_json(indent=2))
        ans=input("\n Do you want to save the recommendations: (y/n) : ")
        if ans=='y':
            save_recommemdation(ai_recommendations)
        resp=input("\n\n Do you want to continue? (Type 'EXIT' to leave.): ")
        if resp=='EXIT':
            break
main()