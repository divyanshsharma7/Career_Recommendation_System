// recommend.js
function calculateScores() {
    function safeParse(value) {
        var num = parseFloat(value);
        return isNaN(num) ? 0 : num;
    }

    var mathScore = safeParse(document.getElementById("math_score").value);
    var historyScore = safeParse(document.getElementById("history_score").value);
    var physicsScore = safeParse(document.getElementById("physics_score").value);
    var chemistryScore = safeParse(document.getElementById("chemistry_score").value);
    var biologyScore = safeParse(document.getElementById("biology_score").value);
    var englishScore = safeParse(document.getElementById("english_score").value);
    var geographyScore = safeParse(document.getElementById("geography_score").value);

    var totalScore = mathScore + historyScore + physicsScore + chemistryScore + biologyScore + englishScore + geographyScore;

    // Count only filled subjects for average
    var count = 0;
    var scores = [mathScore, historyScore, physicsScore, chemistryScore, biologyScore, englishScore, geographyScore];
    for (var i = 0; i < scores.length; i++) {
        if (scores[i] !== 0) count++;
    }

    var averageScore = count > 0 ? totalScore / count : 0;

    // Display results dynamically
    document.getElementById("total_score").value = totalScore.toFixed(2);
    document.getElementById("average_score").value = averageScore.toFixed(2);
}

// Optional: automatically calculate as user types
window.addEventListener('input', function() {
    calculateScores();
});
