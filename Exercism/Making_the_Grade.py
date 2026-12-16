def round_scores(student_scores):
    student_scores.reverse()
    return [round(student_score) for student_score in student_scores]

def count_failed_students(student_scores):
    count = 0
    for student_pass in student_scores:
        if student_pass <= 40:
            count += 1
    return count


def above_threshold(student_scores, threshold):
    word = []
    for i in range(len(student_scores)):
        if student_scores[i]  >= threshold :
            word.append(student_scores[i])
    return word
    


def letter_grades(highest):
    grade = ( highest - 40) / 4
    return [int(41 + grade * i) for i in range(4)]
        


def student_ranking(student_scores, student_names):
    i = 0
    student = []
    for name, score in zip(student_names ,student_scores):
        i +=1
        student.append(f'{i}. {name}: {score}')
    return student


def perfect_score(student_info):
    for student in student_info:
        if 100 in student:
            return student
    return []