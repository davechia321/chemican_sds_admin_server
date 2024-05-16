#! /usr/bin/env bash
cd ..

set -a
source .dev.env
set +a

# Create initial data in DB
echo -e "Enter your email. ex) f-oda@good-mgr.com"
read -p "Email: " user_email

if [ "$user_email" = "" ]; then
    echo "Please enter email."
    exit 1
fi

echo -e "\nEnter password: Passwords must contain more than 8 characters and at least one upper case letter, one lower case letter, one number, and one special character."
read -sp "Password: " password

echo -e "\nEnter password again"
read -sp "Password: " password_comfirmation

if [ "$password" != "$password_comfirmation" ]; then
    echo -e "Passwords do not match."
    exit 1
fi

poetry run python app/db/init_db.py $user_email $password

echo "                                                                      "
echo "█        █ ████  █       ███    ███   █     █   ████    ██████   ███  "
echo "█   ██  ██ █     █     ██     ██  ██  ██    ██  █         ██   ██  ██ "
echo " █  ██  █  █     █     █      █    █  ██   ███  █         ██   █    █ "
echo " █ █ █  █  █     █     █      █     █ █ █  █ █  █         ██   █     █"
echo " █ █  █ █  ████  █     █      █     █ █ █  █ █  ████      ██   █     █"
echo " ███  ██   █     █     █      █    ██ █ █ █  █  █         ██   █    ██"
echo "  ██  ██   █     █     █      █    █  █  ██  █  █         ██   █    █ "
echo "  █    █   ████  ████   ████   ████   █  █   █  ████      ██    ████  "
echo "                                                                      "
echo "                                                                      "
echo "                                                                      "
echo "                                                                      "
echo "                                                                      "
echo "                                                                      "
echo "   ███  █    █  ████  █     █   ██    ███    █    █    █              "
echo " ██     █    █  █     ██    ██  █   ██      ██    ██   █              "
echo " █      █    █  █     ██   ███  █   █       █ █   ███  █              "
echo " █      █   ██  █     █ █  █ █  █   █       █ █   █ █  █              "
echo " █      ██████  ████  █ █  █ █  █   █      ██ ██  █  █ █              "
echo " █      █    █  █     █ █ █  █  █   █      █████  █  ███              "
echo " █      █    █  █     █  ██  █  █   █      █   █  █   ██              "
echo "  ████  █    █  ████  █  █   █  ██   ████ █     █ █    █              "
echo "                                                                      "

echo -e "################################################"
echo -e "                                                "
echo -e "Admin and Client users are created successfully!!"
echo -e "Admin User Email: ${user_email/@/+admin@}"
echo -e "Client User Email: ${user_email/@/+client@}"
echo -e "                                                "
echo -e "################################################"
