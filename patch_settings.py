import sys

path = sys.argv[1]
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

new_pref = '''    <CheckBoxPreference
        android:key="custom_cyrillic_to_russian"
        android:title="Kirill matnni ruscha o'qish"
        android:summary="Kirill yozuvidagi matnni rus ovozida talaffuz qilish"
        android:defaultValue="false" />
'''

anchor = "</PreferenceScreen>"

if anchor not in content:
    print("XATO: </PreferenceScreen> ankeri topilmadi - RHVoice manbasi o'zgargan bo'lishi mumkin")
    sys.exit(1)

if "custom_cyrillic_to_russian" in content:
    print("custom_cyrillic_to_russian allaqachon mavjud - o'tkazib yuborildi")
    sys.exit(0)

idx = content.rindex(anchor)
content = content[:idx] + new_pref + content[idx:]

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("settings.xml muvaffaqiyatli patch qilindi")
