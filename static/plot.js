function showFields(value) {
    document.getElementById("normal-fields").style.display = (value == "normal") ? "block" : "none";
    document.getElementById("binomial-fields").style.display = (value == "binomial") ? "block" : "none";
    document.getElementById("poisson-fields").style.display = (value == "poisson") ? "block" : "none";
}