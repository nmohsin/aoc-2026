plugins {
    java
    application
}

java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(25)
    }
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation(platform("org.junit:junit-bom:5.13.4"))
    testImplementation("org.junit.jupiter:junit-jupiter")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher")
}

// Lint: compile with all javac warnings turned into errors.
tasks.withType<JavaCompile> {
    options.compilerArgs.addAll(listOf("-Xlint:all", "-Werror"))
}

tasks.test {
    useJUnitPlatform()
    testLogging { events("passed", "failed", "skipped") }
}

// Run a day with: ./gradlew run -Pday=00 [-Pinput=path]
application {
    mainClass = "aoc.Day" + (findProperty("day") ?: "00")
}

tasks.named<JavaExec>("run") {
    workingDir = rootDir
    findProperty("input")?.let { args(it.toString()) }
}
