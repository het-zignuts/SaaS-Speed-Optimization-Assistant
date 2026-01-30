def print_recommendation(i, rec):
    print(f'\n============================== {i}. {rec["title"]} ==================================================')
    print(f'Requirement: {rec["requirement"]}')
    print(f'Complexity: {rec["complexity"]}')
    print(f'Expected Performance Impact: {rec["expected_performance_impact"]}')
    print(f'Additional Developer Notes: ')
    if len(rec["additional_developer_notes"])>0:
        for note in rec["additional_developer_notes"]:
            print(f"    # {note}")
    else:
        print(" None")