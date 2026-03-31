from django import forms

class CourseForm(forms.Form):
    student_name = forms.CharField(label="Student Name", max_length=100)
    course_name = forms.CharField(label="Course Name", max_length=100)
    email = forms.EmailField(label="Email")


class EmailForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=200)
    message = forms.CharField(widget=forms.Textarea)