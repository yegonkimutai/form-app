from django import forms
from .models import CustomerForm
from .widgets import MultiFileInput 

class CustomerFormForm(forms.ModelForm):
    images = forms.FileField(
        widget=MultiFileInput(),
        required=False,
        label="一次上传三张图片（可多批）"
    )

    class Meta:
        model = CustomerForm
        fields = [
            'jingli', 'kehu', 'gonghao',
            'taocan', 'laiyuan', 'zhuka', 'yuyue'
        ]
        widgets = {
            field: forms.TextInput(attrs={
                'class': 'form-input',
                'required': 'required',
            })
            for field in fields
        }
