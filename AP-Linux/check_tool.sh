#!/bin/bash

# ১. ইউজারের কাছ থেকে ইনপুট নেওয়া
read -p "আপনার নাম লিখুন: " USER_NAME
echo "স্বাগতম, $USER_NAME!"

# ২. শর্ত (if/else) দিয়ে ফাইল চেক করা
echo "--- ফাইল চেক ---"
if [ -f "hello.py" ]; then
    echo "hello.py ফাইলটি আছে!"
else
    echo "hello.py ফাইলটি পাওয়া যায়নি!"
fi

# ৩. লুপ (for) দিয়ে এই ফোল্ডারের সব ফাইল লিস্ট করা
echo "--- এই ফোল্ডারের ফাইলসমূহ ---"
for file in *; do
    echo "ফাইল: $file"
done
