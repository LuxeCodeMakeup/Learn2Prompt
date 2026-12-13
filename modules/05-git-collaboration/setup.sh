#!/bin/sh
# Run with sh from the Learn2Prompt root. Only the new lab path goes to stdout.
set -eu
src=projects/assignment-tracker
test -f "$src/solution/tracker.py" || {
    echo "Start at the Learn2Prompt root." >&2
    exit 1
}
# Ignore inherited repositories and identity overrides during setup.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY
unset GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_ALLOW_PROTOCOL=file
lab=$(mktemp -d)
lab=$(cd "$lab" && pwd -P)
git init -q --bare -b main "$lab/team.git"
git init -q -b main "$lab/ani"
configure_student() {
    git -C "$1" config --local user.name "$2"
    git -C "$1" config --local user.email "$3"
    git -C "$1" config --local commit.gpgSign false
    git -C "$1" config --local merge.conflictStyle merge
}
configure_student "$lab/ani" Ani ani@example.invalid
mkdir "$lab/ani/tests"
cp "$src/solution/tracker.py" "$lab/ani/"
cp "$src/solution/tests/test_tracker.py" "$lab/ani/tests/"
sed -n '2p' "$src/data/sample_tasks.csv" | tr -d '\r' > "$lab/ani/task.csv"
test "$(cat "$lab/ani/task.csv")" = '1,Calibrate force sensor,Ani,doing'
(
    cd "$lab/ani"
    git remote add origin "$lab/team.git"
    git add -- tracker.py tests/test_tracker.py task.csv
    git commit -q -m "Copy Project A and extract task 1"
    git push -q -u origin main
)
git clone -q "$lab/team.git" "$lab/aram"
configure_student "$lab/aram" Aram aram@example.invalid
printf '%s\n' "$lab"
