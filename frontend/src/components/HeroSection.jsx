import UrlInput from "./UrlInput";

export default function HeroSection() {
  return (
    <section className="max-w-7xl mx-auto px-6 pt-24 pb-20">
      <h1 className="text-5xl md:text-6xl font-extrabold tracking-tight text-gray-900 max-w-3xl">
        Know the truth <br />
        <span className="text-indigo-600">behind the stars.</span>
      </h1>

      <p className="mt-6 text-lg text-gray-600 max-w-2xl">
        Analyze real customer sentiment across e-commerce platforms using AI.
      </p>

      <UrlInput />
    </section>
  );
}
