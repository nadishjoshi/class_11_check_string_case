def analyze_string(text):
    vowels = 0
    consonants = 0
    uppercase = 0
    lowercase = 0
    
    vowel_set = set("aeiouAEIOU")
    
    for char in text:
        # Check for uppercase and lowercase
        if char.isupper():
            uppercase += 1
        elif char.islower():
            lowercase += 1
            
        # Check for vowels and consonants (letters only)
        if char.isalpha():
            if char in vowel_set:
                vowels += 1
            else:
                consonants += 1
                
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")
    print(f"Uppercase: {uppercase}")
    print(f"Lowercase: {lowercase}")

# Example usage
sample_text = "Hello World! 123"
analyze_string(sample_text)
