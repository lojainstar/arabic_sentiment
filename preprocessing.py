import re
from typing import List

class ArabicPreprocessor:

    def clean(self, text: str) -> str:
        text = re.sub(r'[\u064B-\u065F]', '', text)  # تشكيل
        text = re.sub(r'[إأآٱ]', 'ا', text)          # توحيد الألف
        text = text.replace('ة', 'ه')
        text = re.sub(r'http\S+', '', text)          # روابط
        text = re.sub(r'@\w+', '', text)             # منشن
        text = text.replace('#', '')
        text = re.sub(r'[^\w\s\u0600-\u06FF]', '', text)
        text = re.sub(r'(.)\1+', r'\1', text)        # تكرار الحروف
        return text.strip()

    def tokenize(self, text: str) -> List[str]:
        return text.split()
