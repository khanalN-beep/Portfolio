function calculateAverage(scores) {
  const sum = scores.reduce((acc, curr) => acc + curr, 0);
  return Number((sum / scores.length).toFixed(2));
}

function getGrade(average) {
  if (average >= 90) return "A";
  else if (average >= 80) return "B";
  else if (average >= 70) return "C";
  else if (average >= 60) return "D";
  else return "F";
}

function processStudents(students) {
  return students.map(student => {
    const avg = student.scores.reduce((a, b) => a + b) / student.scores.length;
    return {
      name: student.name,
      average: Math.round(avg * 100) / 100,
      grade: avg >= 90 ? 'A' :
             avg >= 80 ? 'B' :
             avg >= 70 ? 'C' :
             avg >= 60 ? 'D' : 'F'
    };
  });
}


function findHonorRoll(processedStudents) {
  let honorRollNames = [];
  processedStudents.forEach((student) => {
    if (student.grade === "A" || student.grade === "B") {
      honorRollNames.push(student.name);
    }
  });
  console.log("Honor Roll: " + honorRollNames.join(", "));
}

function getClassStats(processedStudents) {
  return processedStudents.reduce(
    (stats, student) => {
      stats.totalStudents++;

      stats.sumAverages += student.average;
      stats.gradeDistribution[student.grade] =
        (stats.gradeDistribution[student.grade] || 0) + 1;

      return stats;
    },
    {
      totalStudents: 0,
      sumAverages: 0,
      gradeDistribution: { A: 0, B: 0, C: 0, D: 0, F: 0 },
    }
  );
}