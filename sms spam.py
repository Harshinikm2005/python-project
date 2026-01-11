import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import winsound
import time

# 1️⃣ Load dataset
data = pd.read_csv("SMSSpamCollection", sep="\t", header=None, names=["label", "text"])
data['label_num'] = data['label'].map({'ham': 0, 'spam': 1})

# 2️⃣ Vectorize
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data['text'])
y = data['label_num']

# 3️⃣ Train model
model = MultinomialNB()
model.fit(X, y)

# 4️⃣ Trusted senders
trusted_senders = ["Mom", "Alice", "Bob"]

# 5️⃣ Detection function
def detect_sms(message, sender=None):
    msg_vec = vectorizer.transform([message])
    pred = model.predict(msg_vec)

    # Trusted sender
    if sender in trusted_senders:
        winsound.Beep(800, 300)
        return "Ham (from trusted sender) ✅"
    
    # Ham
    if pred[0] == 0:
        winsound.Beep(800, 300)
        return "Ham ✅"
    
    # Spam
    print("⚠️ Spam detected! Press Enter to stop the alert...")
    try:
        while True:
            winsound.Beep(1000, 500)
            time.sleep(0.1)
            # Non-blocking check for Enter
            # Just wait for user to press Enter
            if input("Press Enter to stop beep: ") == "":
                break
    except KeyboardInterrupt:
        pass
    return "Spam ❌ (alert stopped)"

# 6️⃣ Main loop
print("SMS Spam Detector (type 'exit' to quit)")
while True:
    sender = input("Enter sender name: ")
    if sender.lower() == "exit":
        break
    message = input("Enter SMS message: ")
    if message.lower() == "exit":
        break
    
    # Classify after input
    result = detect_sms(message, sender)
    print(f"Result: {result}")
